"""Facebook Pages and Instagram (professional accounts) through the Meta Graph API.

One Facebook Login connects both: the Page you pick, and the Instagram account linked to it.
"""
from pathlib import Path
from urllib.parse import urlencode

from .. import config, store
from ..convert import describe_video, instagram_safe
from .base import Platform, PublishError, NotConnected, check, client, read_chunks, wait_until

SCOPES = ["pages_show_list", "pages_read_engagement", "pages_manage_posts",
          "business_management", "instagram_basic", "instagram_content_publish"]
ACCOUNT_KEY = "meta"


def graph(path=""):
    return f"https://graph.facebook.com/{config.GRAPH_VERSION}/{path}"


def selected_page(account):
    if not account or not account.get("pages"):
        return None
    for p in account["pages"]:
        if p["id"] == account.get("page_id"):
            return p
    return account["pages"][0]


def log_failure(platform, data):
    """Keep a copy of a failure (no tokens) in data/logs/ so it can be shared for diagnosis."""
    import json
    import time
    try:
        d = config.DATA_DIR / "logs"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{platform}-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass


def rupload(c, url, token, video, what, plain=False):
    """Send the whole file to a rupload.facebook.com URL (used by Reels and Instagram).

    plain=True mirrors Meta's Instagram example exactly: the file in one piece, and only
    the Authorization, offset and file_size headers."""
    size = video.stat().st_size
    headers = {"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(size)}
    if plain and size <= 1024 ** 3:
        return check(c.post(url, headers=headers, content=video.read_bytes()), what)
    return check(c.post(url, headers={**headers, "Content-Length": str(size),
                                      "Content-Type": "application/octet-stream"},
                        content=read_chunks(video, 4 * 1024 * 1024)), what)


class _Meta(Platform):
    account_key = ACCOUNT_KEY

    def configured(self):
        return bool(config.META_APP_ID and config.META_APP_SECRET)

    def setup_hint(self):
        return "Set META_APP_ID and META_APP_SECRET in publisher/.env"

    def auth_url(self, state, verifier=None):
        params = {"client_id": config.META_APP_ID, "redirect_uri": config.redirect_uri("meta"),
                  "state": state, "response_type": "code"}
        if config.META_CONFIG_ID:
            # Facebook Login for Business: the permissions live in the configuration.
            params["config_id"] = config.META_CONFIG_ID
        else:
            params["scope"] = ",".join(SCOPES)
        return f"https://www.facebook.com/{config.GRAPH_VERSION}/dialog/oauth?" + urlencode(params)

    def handle_callback(self, code, state_data):
        with client() as c:
            short = check(c.get(graph("oauth/access_token"), params={
                "client_id": config.META_APP_ID, "client_secret": config.META_APP_SECRET,
                "redirect_uri": config.redirect_uri("meta"), "code": code}), "Facebook sign-in")
            long = check(c.get(graph("oauth/access_token"), params={
                "grant_type": "fb_exchange_token", "client_id": config.META_APP_ID,
                "client_secret": config.META_APP_SECRET,
                "fb_exchange_token": short["access_token"]}), "Getting a long-lived Facebook token")
            user_token = long["access_token"]
            me = check(c.get(graph("me"), params={"fields": "name", "access_token": user_token}),
                       "Reading your Facebook profile")
            pages = []
            url, params = graph("me/accounts"), {
                "fields": "id,name,access_token,instagram_business_account{id,username}",
                "access_token": user_token, "limit": 100}
            while url:
                data = check(c.get(url, params=params), "Listing your Facebook Pages")
                for p in data.get("data", []):
                    ig = p.get("instagram_business_account")
                    pages.append({"id": p["id"], "name": p["name"], "token": p["access_token"],
                                  "ig": {"id": ig["id"], "username": ig.get("username", "")} if ig else None})
                url, params = data.get("paging", {}).get("next"), None
        if not pages:
            raise PublishError("No Facebook Pages found. Posting through the API needs a Page "
                               "(personal profiles aren't supported). Create a Page and make sure you "
                               "ticked it when Facebook asked which Pages to allow.")
        with_ig = [p for p in pages if p["ig"]]
        return {"name": me.get("name", ""), "user_token": user_token, "pages": pages,
                "page_id": (with_ig or pages)[0]["id"]}

    def describe(self, account):
        page = selected_page(account)
        return page["name"] if page else "no Page"


class Facebook(_Meta):
    name = "facebook"
    label = "Facebook"

    def publish(self, account, video, opts, report):
        page = selected_page(account)
        if not page:
            raise NotConnected("Facebook is not connected")
        if opts.get("as_reel"):
            return self._reel(page, video, opts, report)
        report(0.05, "Uploading to your Page")
        thumb = Path(opts["thumbnail"]) if opts.get("thumbnail") else None
        with client() as c, open(video, "rb") as f:
            files = {"source": (video.name, f, "video/mp4")}
            if thumb and thumb.exists():
                files["thumb"] = (thumb.name, thumb.read_bytes(),
                                  "image/png" if thumb.suffix.lower() == ".png" else "image/jpeg")
            data = check(c.post(
                f"https://graph-video.facebook.com/{config.GRAPH_VERSION}/{page['id']}/videos",
                data={"title": (opts.get("title") or "")[:255],
                      "description": opts.get("description") or "",
                      "access_token": page["token"]},
                files=files), "Facebook video upload")
        return {"url": f"https://www.facebook.com/watch/?v={data['id']}"}

    def _reel(self, page, video, opts, report):
        tok = {"access_token": page["token"]}
        with client() as c:
            start = check(c.post(graph(f"{page['id']}/video_reels"),
                                 data={"upload_phase": "start", **tok}), "Starting the Facebook Reel")
            vid = start["video_id"]
            report(0.1, "Uploading the Reel")
            rupload(c, start["upload_url"], page["token"], video, "Facebook Reel upload")
            report(0.7, "Publishing the Reel")
            check(c.post(graph(f"{page['id']}/video_reels"), data={
                "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
                "description": opts.get("description") or "", **tok}), "Publishing the Facebook Reel")

            def ready():
                st = check(c.get(graph(vid), params={"fields": "status", **tok}),
                           "Checking the Reel").get("status", {})
                if st.get("video_status") == "error":
                    raise PublishError(f"Facebook rejected the Reel: {st}")
                return st.get("publishing_phase", {}).get("status") == "complete" or \
                    st.get("video_status") == "ready"
            report(0.8, "Facebook is processing the Reel")
            wait_until(ready, "Facebook to process the Reel")
        return {"url": f"https://www.facebook.com/reel/{vid}"}


class Instagram(_Meta):
    name = "instagram"
    label = "Instagram"

    def describe(self, account):
        page = selected_page(account)
        if page and page["ig"]:
            return "@" + page["ig"]["username"]
        return "no Instagram linked to this Page"

    def publish(self, account, video, opts, report):
        page = selected_page(account)
        if not page:
            raise NotConnected("Instagram is not connected")
        if not page["ig"]:
            raise PublishError(f"The Page '{page['name']}' has no Instagram professional account linked. "
                               "Link one in Instagram settings (Account type: Business or Creator).")
        ig = page["ig"]["id"]
        original = video
        video = instagram_safe(video, report)
        tried = []          # what happened at each attempt, for the error message
        hidden = None
        fields = self._fields(opts)
        tokens = [("Page", page["token"])] + ([("user", account["user_token"])] if account.get("user_token") else [])

        with client() as c:
            def process_and_publish(cid, token):
                """Wait for Instagram to process the container. Returns the permalink, or None on ERROR."""
                state = {}

                def finished():
                    st = check(c.get(graph(cid), params={"fields": "status_code,status", "access_token": token}),
                               "Checking the Instagram upload")
                    state.update(st)
                    return st.get("status_code") in ("FINISHED", "PUBLISHED", "ERROR", "EXPIRED")
                report(0.6, "Instagram is processing the video")
                wait_until(finished, "Instagram to process the video", every=8)
                if state.get("status_code") != "FINISHED" and state.get("status_code") != "PUBLISHED":
                    return None, state.get("status") or state.get("status_code")
                report(0.9, "Publishing")
                media = check(c.post(graph(f"{ig}/media_publish"),
                                     data={"creation_id": cid, "access_token": token}), "Publishing on Instagram")
                link = check(c.get(graph(media["id"]), params={"fields": "permalink", "access_token": token}),
                             "Reading the post link")
                return link.get("permalink", "") or "https://www.instagram.com/", None

            try:
                # 1) Direct upload, first with the Page token, then with the user token.
                for who, tok in tokens:
                    report(0.1, f"Uploading to Instagram (direct, {who} token)")
                    container = check(c.post(graph(f"{ig}/media"), data={
                        **fields, "upload_type": "resumable", "access_token": tok}), "Creating the Instagram post")
                    try:
                        rupload(c, container["uri"], tok, video, "upload", plain=True)
                    except PublishError as e:
                        tried.append(f"direct upload ({who} token): refused: {e}")
                        continue
                    url, err = process_and_publish(container["id"], tok)
                    if url:
                        return {"url": url}
                    tried.append(f"direct upload ({who} token): uploaded, then processing failed: {err}")
                    break   # the upload itself works; a second token won't change processing
                else:
                    # 1b) Same again with only the essential fields (no cover offset, no share-to-feed).
                    minimal = {"media_type": "REELS", "caption": fields["caption"]}
                    report(0.12, "Uploading to Instagram (direct, basic settings)")
                    container = check(c.post(graph(f"{ig}/media"), data={
                        **minimal, "upload_type": "resumable", "access_token": page["token"]}),
                        "Creating the Instagram post")
                    try:
                        rupload(c, container["uri"], page["token"], video, "upload")
                        url, err = process_and_publish(container["id"], page["token"])
                        if url:
                            return {"url": url, "note": "posted with basic settings (no cover frame)"}
                        tried.append(f"direct upload (basic settings): processing failed: {err}")
                    except PublishError as e:
                        tried.append(f"direct upload (basic settings): refused: {e}")

                # 2) A link to a hidden copy on the Facebook Page, without the cover offset this time.
                report(0.15, "Trying another way: via a hidden copy on your Facebook Page")
                try:
                    hidden, link = self._hidden_copy(c, page, video, report)
                except PublishError as e:
                    tried.append(f"link via Facebook: {e}")
                else:
                    plain = {k: v for k, v in fields.items() if k != "thumb_offset"}
                    container = check(c.post(graph(f"{ig}/media"), data={
                        **plain, "video_url": link, "access_token": page["token"]}),
                        "Creating the Instagram post from the link")
                    url, err = process_and_publish(container["id"], page["token"])
                    if url:
                        return {"url": url, "note": "posted without the chosen cover frame"}
                    tried.append(f"link via Facebook: processing failed: {err}")
            finally:
                if hidden:
                    try:  # the hidden Facebook copy was only a stepping stone
                        c.delete(graph(hidden), params={"access_token": page["token"]})
                    except Exception:
                        pass

        info = describe_video(video)
        log_failure("instagram", {"tried": tried, "video": info, "ig_user": ig, "page": page["name"],
                                  "graph_version": config.GRAPH_VERSION, "app_version": config.VERSION})
        raise PublishError(
            "Instagram didn't accept the video. What was tried: " + " | ".join(tried)
            + f" | Video sent: {info}" + (" (converted copy)" if video != original else " (original file)")
            + f" | App version {config.VERSION}")

    @staticmethod
    def _fields(opts):
        return {"media_type": "REELS",
                "caption": (opts.get("caption") or "")[:2200],
                "share_to_feed": "true" if opts.get("share_to_feed", True) else "false",
                **({"thumb_offset": str(opts["cover_ms"])} if opts.get("cover_ms") is not None else {})}

    def _hidden_copy(self, c, page, video, report):
        """Upload an unpublished video to the Page and return (video_id, its download link)."""
        with open(video, "rb") as f:
            vid = check(c.post(
                f"https://graph-video.facebook.com/{config.GRAPH_VERSION}/{page['id']}/videos",
                data={"published": "false", "access_token": page["token"]},
                files={"source": (video.name, f, "video/mp4")}),
                "Uploading a hidden copy to your Facebook Page")["id"]
        report(0.3, "Waiting for Facebook to prepare the link")
        found = {}

        def ready():
            info = check(c.get(graph(vid), params={"fields": "source,status", "access_token": page["token"]}),
                         "Reading the hidden copy")
            if (info.get("status") or {}).get("video_status") == "error":
                raise PublishError("Facebook couldn't process the video, so Instagram can't use it either")
            if info.get("source") and (info.get("status") or {}).get("video_status") in (None, "ready"):
                found["url"] = info["source"]
                return True
            return False
        wait_until(ready, "Facebook to prepare the video link", every=6)
        return vid, found["url"]


def set_page(page_id):
    account = store.get_account(ACCOUNT_KEY)
    if not account or not any(p["id"] == page_id for p in account["pages"]):
        raise PublishError("Unknown Page")
    account["page_id"] = page_id
    store.save_account(ACCOUNT_KEY, account)
