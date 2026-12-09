"""The web app: one page to pick a video, review it per platform, and confirm."""
import hmac
import re
import secrets
import shutil
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from . import config, episodes, jobs, store
from .platforms import PLATFORMS, META_KEY, PublishError, account_key
from .platforms.meta import set_page, selected_page
from .studio.routes import router as studio_router

STATIC = config.HERE / "static"
# Sign-in flows: Facebook and Instagram share one Meta login.
AUTH = {"youtube": PLATFORMS["youtube"], "meta": PLATFORMS["facebook"], "tiktok": PLATFORMS["tiktok"]}
ALLOWED = {
    "youtube": {"title", "description", "tags", "privacy", "made_for_kids", "publish_at",
                "category_id", "language", "captions", "thumbnail", "short"},
    "facebook": {"title", "description", "as_reel", "thumbnail"},
    "instagram": {"caption", "share_to_feed", "cover_ms"},
    "tiktok": {"caption", "mode", "privacy", "disable_comment", "disable_duet", "disable_stitch", "cover_ms"},
}


def _session_secret():
    if config.SECRET_KEY:
        return config.SECRET_KEY
    f = config.DATA_DIR / "session.key"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(secrets.token_urlsafe(48))
        f.chmod(0o600)
    return f.read_text().strip()


app = FastAPI(title="One-click video publisher", docs_url=None, redoc_url=None)
app.mount("/static", StaticFiles(directory=STATIC), name="static")
app.include_router(studio_router)


def logged_in(request):
    return not config.APP_PASSWORD or request.session.get("ok") is True


@app.middleware("http")
async def require_login(request: Request, call_next):
    path = request.url.path
    # Sign-in callbacks are protected by their single-use state instead, because a platform may
    # send the browser back to 127.0.0.1 while the app's cookie belongs to localhost.
    if path.startswith(("/static/", "/login")) or (path.startswith("/auth/") and path.endswith("/callback")) \
            or logged_in(request):
        return await call_next(request)
    if path.startswith("/api/"):
        return JSONResponse({"detail": "Sign in first"}, status_code=401)
    return RedirectResponse("/login")


# Added last so it runs first: the login check above needs the session.
app.add_middleware(SessionMiddleware, secret_key=_session_secret(), session_cookie="publisher",
                   same_site="lax", https_only=config.BASE_URL.startswith("https://"),
                   max_age=30 * 86400)


# ---------------------------------------------------------------- pages
@app.get("/", response_class=HTMLResponse)
def index():
    return FileResponse(STATIC / "index.html")


@app.get("/login", response_class=HTMLResponse)
def login_page():
    return FileResponse(STATIC / "login.html")


@app.post("/login")
async def login(request: Request):
    form = await request.form()
    if config.APP_PASSWORD and hmac.compare_digest(str(form.get("password", "")), config.APP_PASSWORD):
        request.session["ok"] = True
        return RedirectResponse("/", status_code=303)
    time.sleep(1)
    return RedirectResponse("/login?wrong=1", status_code=303)


@app.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=303)


# ---------------------------------------------------------------- accounts
@app.get("/api/status")
def status():
    out = {"version": config.VERSION, "dry_run": config.DRY_RUN, "base_url": config.BASE_URL, "password": bool(config.APP_PASSWORD),
           "platforms": []}
    for name, p in PLATFORMS.items():
        account = store.get_account(account_key(name))
        out["platforms"].append({
            "name": name, "label": p.label, "configured": p.configured() or config.DRY_RUN,
            "connected": bool(account) or config.DRY_RUN,
            "account": p.describe(account) if account else ("dry run" if config.DRY_RUN else ""),
            "auth": "meta" if name in ("facebook", "instagram") else name,
            "hint": p.setup_hint(),
        })
    meta = store.get_account(META_KEY)
    if meta:
        page = selected_page(meta)
        out["meta_pages"] = [{"id": pg["id"], "name": pg["name"],
                              "instagram": pg["ig"]["username"] if pg["ig"] else "",
                              "selected": pg["id"] == page["id"]} for pg in meta["pages"]]
    return out


@app.get("/auth/{flow}/start")
def auth_start(flow: str, request: Request):
    p = AUTH.get(flow)
    if not p:
        raise HTTPException(404)
    if not p.configured():
        raise HTTPException(400, p.setup_hint())
    state = secrets.token_urlsafe(24)
    verifier = secrets.token_urlsafe(64)[:64]   # PKCE, used by TikTok desktop sign-in
    now = time.time()
    for old in [k for k, v in _pending.items() if now - v["at"] > 900]:
        _pending.pop(old, None)
    _pending[state] = {"flow": flow, "verifier": verifier, "at": now}
    return RedirectResponse(p.auth_url(state, verifier))


# Sign-ins in progress, keyed by their random state (kept here rather than in the cookie,
# so the return trip works even if it lands on 127.0.0.1 instead of localhost).
_pending = {}


@app.get("/auth/{flow}/callback", response_class=HTMLResponse)
def auth_callback(flow: str, request: Request, code: str = "", state: str = "", error: str = "",
                  error_description: str = ""):
    p = AUTH.get(flow)
    if not p:
        raise HTTPException(404)
    pending = _pending.pop(state, None) if state else None
    if error:
        return _back(f"Sign-in was cancelled or refused: {error_description or error}")
    if not pending or pending["flow"] != flow or time.time() - pending["at"] > 900 or not code:
        return _back("The sign-in link expired. Try connecting again.")
    verifier = pending["verifier"]
    try:
        account = p.handle_callback(code, {"verifier": verifier})
    except PublishError as e:
        return _back(str(e))
    store.save_account(getattr(p, "account_key", p.name), account)
    return RedirectResponse(f"{config.BASE_URL}/?connected={flow}")


def _back(message):
    from urllib.parse import quote
    return RedirectResponse(f"{config.BASE_URL}/?error=" + quote(message[:500]))


@app.post("/api/disconnect/{flow}")
def disconnect(flow: str):
    p = AUTH.get(flow)
    if not p:
        raise HTTPException(404)
    store.delete_account(getattr(p, "account_key", p.name))
    return {"ok": True}


@app.post("/api/meta/page")
async def choose_page(request: Request):
    body = await request.json()
    try:
        set_page(str(body.get("page_id", "")))
    except PublishError as e:
        raise HTTPException(400, str(e))
    return {"ok": True}


@app.get("/api/tiktok/creator")
def tiktok_creator():
    if config.DRY_RUN:
        return {"creator_nickname": "dry run", "privacy_level_options":
                ["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "SELF_ONLY"], "max_video_post_duration_sec": 600}
    account = store.get_account("tiktok")
    if not account:
        raise HTTPException(400, "TikTok is not connected")
    try:
        return PLATFORMS["tiktok"].creator_info(account)
    except PublishError as e:
        raise HTTPException(400, str(e))


# ---------------------------------------------------------------- videos
@app.get("/api/episodes")
def list_episodes():
    return episodes.list_episodes()


@app.post("/api/upload")
def upload(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in (".mp4", ".mov", ".m4v"):
        raise HTTPException(400, "Upload an MP4 or MOV video")
    config.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(file.filename).stem)[:60] or "video"
    name = f"{time.strftime('%Y%m%d-%H%M%S')}-{secrets.token_hex(3)}-{stem}{suffix}"
    with open(config.UPLOAD_DIR / name, "wb") as out:
        shutil.copyfileobj(file.file, out, 4 * 1024 * 1024)
    return {"upload": name, "name": file.filename}


@app.post("/api/upload-image")
def upload_image(file: UploadFile = File(...)):
    """A custom thumbnail. YouTube accepts JPG or PNG up to 2 MB (1280x720 looks best)."""
    suffix = Path(file.filename or "").suffix.lower()
    if suffix == ".jpeg":
        suffix = ".jpg"
    if suffix not in (".jpg", ".png"):
        raise HTTPException(400, "Choose a JPG or PNG image for the thumbnail")
    data = file.file.read(2 * 1024 * 1024 + 1)
    if len(data) > 2 * 1024 * 1024:
        raise HTTPException(400, "The thumbnail must be smaller than 2 MB (YouTube's limit). "
                                 "Save it as JPG, or make it 1280x720.")
    config.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    name = f"thumb-{time.strftime('%Y%m%d-%H%M%S')}-{secrets.token_hex(3)}{suffix}"
    (config.UPLOAD_DIR / name).write_bytes(data)
    return {"path": str((config.UPLOAD_DIR / name).resolve()), "name": file.filename}


@app.get("/api/video")
def video_file(episode: str = "", file: str = "", upload: str = ""):
    """Lets the page preview the chosen video (to pick a thumbnail frame)."""
    try:
        path = ((config.UPLOAD_DIR / Path(upload).name) if upload
                else episodes.resolve_video(episode, file))
    except (ValueError, FileNotFoundError):
        raise HTTPException(404)
    if not path.exists():
        raise HTTPException(404)
    return FileResponse(path, media_type="video/mp4")


@app.get("/api/image")
def image_file(path: str):
    p = Path(path)
    if p.suffix.lower() not in (".jpg", ".jpeg", ".png") or not _inside(p, *config.OUTPUT_DIRS, config.UPLOAD_DIR) \
            or not p.exists():
        raise HTTPException(404)
    return FileResponse(p)


def _inside(path, *roots):
    p = Path(path).resolve()
    return any(r.resolve() in p.parents for r in roots)


def _clean(platform, opts):
    opts = {k: v for k, v in (opts or {}).items() if k in ALLOWED[platform]}
    roots = (*config.OUTPUT_DIRS, config.UPLOAD_DIR)
    if opts.get("thumbnail") and not _inside(opts["thumbnail"], *roots):
        opts["thumbnail"] = ""
    if "cover_ms" in opts:
        try:
            opts["cover_ms"] = max(0, int(float(opts["cover_ms"])))
        except (TypeError, ValueError):
            opts.pop("cover_ms")
    if platform == "youtube":
        opts["captions"] = [c for c in opts.get("captions") or []
                            if isinstance(c, dict) and c.get("path") and _inside(c["path"], *roots)]
        if opts.get("privacy") not in ("private", "unlisted", "public"):
            opts["privacy"] = "private"
        if isinstance(opts.get("tags"), str):
            opts["tags"] = [t.strip() for t in opts["tags"].split(",") if t.strip()]
    return opts


@app.post("/api/posts")
async def create_post(request: Request):
    body = await request.json()
    src = body.get("source") or {}
    try:
        if src.get("upload"):
            video = (config.UPLOAD_DIR / Path(src["upload"]).name).resolve()
            if not video.exists():
                raise FileNotFoundError(src["upload"])
            label = src.get("name") or video.name
        else:
            video = episodes.resolve_video(src.get("episode", ""), src.get("file", ""))
            label = f"{src['episode']} / {src['file']}"
    except (ValueError, FileNotFoundError, KeyError):
        raise HTTPException(400, "Pick a video first")

    platforms = [p for p in body.get("platforms") or [] if p in PLATFORMS]
    if not platforms:
        raise HTTPException(400, "Pick at least one platform")
    missing = [PLATFORMS[p].label for p in platforms
               if not config.DRY_RUN and not store.get_account(account_key(p))]
    if missing:
        raise HTTPException(400, f"Connect {', '.join(missing)} first")

    settings = {p: _clean(p, (body.get("settings") or {}).get(p)) for p in platforms}
    if "tiktok" in platforms and settings["tiktok"].get("mode") != "inbox" and not settings["tiktok"].get("privacy"):
        raise HTTPException(400, "Choose who can see the TikTok post")
    settings["_duration"] = jobs.video_duration(video)
    post_id = store.create_post(video, label, settings, platforms)
    jobs.start(post_id, platforms)
    return {"id": post_id}


@app.get("/api/posts")
def posts():
    return store.list_posts()


@app.get("/api/posts/{post_id}")
def post(post_id: int):
    p = store.get_post(post_id)
    if not p:
        raise HTTPException(404)
    p.pop("settings", None)
    return p


@app.post("/api/posts/{post_id}/retry/{platform}")
def retry(post_id: int, platform: str):
    p = store.get_post(post_id)
    if not p or not any(j["platform"] == platform for j in p["jobs"]):
        raise HTTPException(404)
    job = next(j for j in p["jobs"] if j["platform"] == platform)
    if job["state"] in ("running", "queued", "done"):
        raise HTTPException(400, "Only failed uploads can be retried")
    store.update_job(post_id, platform, state="queued", message="Retrying", progress=0)
    jobs.start(post_id, [platform])
    return {"ok": True}
