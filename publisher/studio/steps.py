"""The Studio's production line: research -> script -> fact-check -> Burmese -> drawings -> photos -> episode -> video.

Every step saves its result in the project, so a failed step can be retried without paying for the earlier ones.
"""
import json
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

from .. import config
from . import ai, photos, prompts

STEPS = ["research", "script", "factcheck", "translate", "drawings", "photos", "episode", "video"]
LABELS = {"research": "Searching articles, books and news", "script": "Writing the script and planning visuals",
          "factcheck": "Checking every fact", "translate": "Translating subtitles into Burmese",
          "drawings": "Drawing the cartoon scenes", "photos": "Finding photos (never used before)",
          "episode": "Putting the episode together", "video": "Making the videos (voice, animation, subtitles)"}

VOICES = {
    "documentary": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.0,
                    "gap_scale": 0.85, "lead": 0.15,
                    "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "michael": {"voice": "michael", "speed": 1.0, "gap_scale": 0.85},
    "george": {"voice": "george", "speed": 1.0, "gap_scale": 0.85},
    "emma": {"voice": "emma", "speed": 1.0, "gap_scale": 0.85},
    "heart": {"voice": "heart", "speed": 1.0, "gap_scale": 0.85},
}

_pool = ThreadPoolExecutor(max_workers=1)  # one production at a time: videos are heavy to make
_lock = threading.Lock()
_running = set()


# ---------------------------------------------------------------- project storage
def project_dir(pid):
    if not re.fullmatch(r"[a-z0-9-]{3,80}", pid or ""):
        raise ValueError("bad project id")
    return config.STUDIO_DIR / pid


def load(pid):
    return json.loads((project_dir(pid) / "project.json").read_text(encoding="utf-8"))


def save(p):
    d = project_dir(p["id"])
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "project.json.tmp"
    tmp.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(d / "project.json")


def list_projects():
    out = []
    if config.STUDIO_DIR.exists():
        for f in config.STUDIO_DIR.glob("*/project.json"):
            try:
                p = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            out.append({k: p.get(k) for k in ("id", "title", "created", "status", "step", "error", "cost")}
                       | {"topic": p["request"]["topic"][:140]})
    return sorted(out, key=lambda x: x["created"] or "", reverse=True)


def slug(text, n=40):
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return s[:n].strip("-") or "video"


def new_project(req):
    pid = f"rbs-{datetime.now():%y%m%d-%H%M}-{slug(req['topic'], 30)}"
    p = {"id": pid, "created": datetime.now().isoformat(timespec="seconds"), "request": req, "title": req["topic"][:80],
         "status": "queued", "step": None, "error": None, "log": [], "cost": {"input": 0, "output": 0, "searches": 0},
         "results": {}}
    save(p)
    return p


# ---------------------------------------------------------------- running
def start(pid, from_step=None, until=None):
    """Run the remaining steps in the background (from_step forces that step and everything after it)."""
    with _lock:
        if pid in _running:
            return False
        _running.add(pid)
    p = load(pid)
    p["status"], p["error"] = "queued", None
    if from_step:
        for s in STEPS[STEPS.index(from_step):]:
            p["results"].pop(s, None)
    save(p)
    _pool.submit(_run, pid, until)
    return True


def is_running(pid):
    return pid in _running


def _run(pid, until):
    p = load(pid)
    meter = ai.Meter(p["cost"])

    def log(msg):
        p["log"].append(f"{datetime.now():%H:%M:%S} {msg}")
        p["log"] = p["log"][-400:]
        save(p)

    try:
        for step in STEPS:
            if step in p["results"]:
                continue
            p["status"], p["step"] = "working", step
            log(LABELS[step] + "...")
            result = globals()["step_" + step](p, meter, log)
            p["results"][step] = result
            p["cost"] = meter.data
            save(p)
            if until and step == until:
                p["status"] = "paused"
                log("Stopped here so you can read the script. Press 'Looks good: make the video' when you are happy with it.")
                break
        else:
            p["status"], p["step"] = "ready", None
            log(f"Done. Claude cost so far: about ${meter.dollars}.")
    except Exception as e:  # shown to the user with a Try again button
        p["status"], p["error"] = "failed", str(e) if isinstance(e, ai.StudioError) else f"{type(e).__name__}: {e}"
        p["cost"] = meter.data
        log("FAILED: " + p["error"])
    finally:
        p["cost_usd"] = meter.dollars
        save(p)
        with _lock:
            _running.discard(pid)


# ---------------------------------------------------------------- steps
def _req(p):
    r = p["request"]
    return {"topic": r["topic"], "direction": r.get("direction") or "(none given: choose the most interesting angle)",
            "minutes": int(r.get("minutes", 7)), "guides": (r.get("guides") or "").strip() or prompts.RBS_GUIDE}


def step_research(p, meter, log):
    r = _req(p)
    msgs = []
    tools = [{"type": "web_search_20260318", "name": "web_search", "max_uses": 15},
             {"type": "web_fetch_20260318", "name": "web_fetch", "max_uses": 10}]
    notes_msg = ai.call(prompts.RESEARCH_SYSTEM, prompts.RESEARCH_PROMPT.format(**r), meter=meter, tools=tools,
                        max_tokens=32000, collect=msgs)
    notes = ai.text_of(notes_msg)
    seen = ai.sources_seen(msgs)
    log(f"  read {len(seen)} web pages, {meter.data['searches']} searches")
    brief = ai.json_of(ai.call("You organise research notes. You never add information.",
                               prompts.STRUCTURE_PROMPT.format(notes=notes), meter=meter,
                               schema=prompts.BRIEF_SCHEMA, max_tokens=24000, effort="low"))
    norm = lambda u: re.sub(r"^https?://(www\.)?|/$|#.*$", "", (u or "").strip().lower())
    seen_n = {norm(u) for u in seen}
    for f in brief["facts"]:
        f["source_opened"] = norm(f["source_url"]) in seen_n
    unopened = sum(1 for f in brief["facts"] if not f["source_opened"])
    log(f"  {len(brief['facts'])} facts, {len(brief['myths'])} myths corrected"
        + (f" ({unopened} facts cite a page Claude did not open: marked for you to check)" if unopened else ""))
    p["title"] = (brief.get("angle") or p["title"])[:100]
    return {"notes": notes, "brief": brief, "pages": seen}


def _brief_text(brief):
    lines = [f"Summary: {brief['summary']}", f"Angle: {brief['angle']}", "", "FACTS:"]
    lines += [f"{f['id']} [{f['confidence']}] {f['fact']} (Source: {f['source_title']}, {f['source_url']})" for f in brief["facts"]]
    lines += ["", "MYTHS (do not repeat as true):"] + [f"- {m['claim']} -> {m['correction']}" for m in brief["myths"]]
    lines += ["", "OPEN QUESTIONS:"] + [f"- {q}" for q in brief["open_questions"]]
    lines += ["", "PLACES:"] + [f"- {x['name']}: lon {x['lon']}, lat {x['lat']}" for x in brief["places"]]
    lines += ["", "NUMBERS FOR CHARTS:"] + [f"- {n['label']} ({n['unit']}, {n['fact_id']}): "
                                            + ", ".join(f"{q['x']}={q['y']}" for q in n["points"]) for n in brief["numbers"]]
    lines += ["", "READING:"] + [f"- {b['author']}, {b['title']} ({b['year']}, {b['kind']})" for b in brief["reading"]]
    return "\n".join(lines)


def _older_topics():
    """Titles of earlier videos, so a new one doesn't repeat them."""
    out = []
    for f in list(config.EPISODES_DIR.glob("*/episode.json")) + list(config.STUDIO_DIR.glob("*/episode/episode.json")):
        try:
            out.append(json.loads(f.read_text(encoding="utf-8")).get("title", ""))
        except Exception:
            pass
    return [t for t in out if t][:60]


def step_script(p, meter, log):
    r = _req(p)
    brief = p["results"]["research"]["brief"]
    older = [t for t in _older_topics() if t != p.get("title")]
    avoid = ("EARLIER VIDEOS ON THE CHANNEL (don't repeat their angle, title or thumbnail wording):\n"
             + "\n".join(f"- {t}" for t in older) + "\n") if older else ""
    plan = ai.json_of(ai.call(prompts.WRITER_SYSTEM, prompts.PLAN_PROMPT.format(
        **r, words=r["minutes"] * 150, brief=_brief_text(brief), avoid=avoid), meter=meter,
        schema=prompts.PLAN_SCHEMA, max_tokens=64000, effort="high"))
    _tidy_plan(plan)
    words = sum(len(l["en"].split()) for s in plan["scenes"] for l in s["lines"])
    log(f"  {len(plan['scenes'])} scenes, {words} words (about {words / 150:.1f} min), {len(plan['shorts'])} shorts")
    p["title"] = plan["title"]
    return {"plan": plan}


def _tidy_plan(plan):
    names = set()
    for i, s in enumerate(plan["scenes"]):
        n = slug(s.get("name") or f"scene-{i}", 30).replace("-", "_") or f"scene_{i}"
        while n in names:
            n += "_2"
        names.add(n)
        s["name"] = n
        s["lines"] = [l for l in s["lines"] if l["en"].strip()] or [{"en": s.get("heading") or "...", "facts": []}]
        s["beats"] = s["beats"][:len(s["lines"])]
        s["timeline"] = s["timeline"][:max(len(s["lines"]), 1) + 2]
    known = {s["name"] for s in plan["scenes"]}
    for sh in plan["shorts"]:
        sh["scenes"] = [slug(x, 30).replace("-", "_") for x in sh["scenes"]]
        sh["scenes"] = [x for x in sh["scenes"] if x in known]
    plan["shorts"] = [sh for sh in plan["shorts"] if sh["scenes"]][:3]


def _script_text(plan):
    out = []
    for s in plan["scenes"]:
        out.append(f"[{s['name']}] ({s['kind']}) {s.get('heading') or s.get('big') or ''}")
        for i, b in enumerate(s["beats"]):
            out.append(f"  beat {i}: {_beat_text(b)}" + (f"  [source chip: {b['ref']}]" if b.get("ref") else ""))
        for i, l in enumerate(s["lines"]):
            out.append(f"  line {i}: {l['en']}  (facts: {', '.join(l['facts']) or 'none'})")
        if s["kind"] == "drawing":
            out.append(f"  drawing: {s['drawing_brief']}")
    return "\n".join(out)


def _beat_text(b):
    k = b["kind"]
    if k == "count":
        return f"{b['prefix']}{b['number']:g}{b['suffix']} {b['label']}"
    if k == "quote":
        return f"\"{b['text']}\" - {b['who']}"
    if k == "table":
        return " | ".join(b["head"]) + " / " + " / ".join(" | ".join(r) for r in b["rows"])
    if k == "line":
        return f"{b['text'] or b['label']}: " + ", ".join(f"{q['x']}={q['y']:g}{b['unit']}" for q in b["points"])
    if k == "bars":
        return f"{b['text']}: " + ", ".join(f"{x['label']} {x['text']}" for x in b["bars"])
    return f"{b['text']}" + (f" ({b['label']})" if b.get("label") else "")


def step_factcheck(p, meter, log):
    plan = p["results"]["script"]["plan"]
    brief = p["results"]["research"]["brief"]
    rep = ai.json_of(ai.call(prompts.CHECK_SYSTEM, prompts.CHECK_PROMPT.format(brief=_brief_text(brief), script=_script_text(plan)),
                             meter=meter, schema=prompts.CHECK_SCHEMA, max_tokens=32000, effort="high"))
    by = {s["name"]: s for s in plan["scenes"]}
    applied = 0
    for it in rep["issues"]:
        s = by.get(it["scene"])
        fix = (it.get("fixed") or "").strip()
        if not s or not fix:
            it["applied"] = False
            continue
        if it["target"] == "line" and 0 <= it["index"] < len(s["lines"]):
            s["lines"][it["index"]]["en"] = fix
            it["applied"] = True
        elif it["target"] == "beat" and 0 <= it["index"] < len(s["beats"]):
            b = s["beats"][it["index"]]
            if b["kind"] in ("big", "value", "quote"):
                b["text"] = fix
            elif b["kind"] == "count":
                b["label"] = fix
            it["applied"] = b["kind"] in ("big", "value", "quote", "count")
        else:
            it["applied"] = False
        applied += bool(it.get("applied"))
    log(f"  verdict: {rep['verdict']}; {len(rep['issues'])} problems found, {applied} fixed automatically")
    if rep["verdict"] == "fail":
        log("  The checker wants a rewrite. Read the report on the review page before you publish.")
    return {"report": rep, "plan": plan}


def _final_plan(p):
    return p["results"].get("factcheck", {}).get("plan") or p["results"]["script"]["plan"]


def step_translate(p, meter, log):
    plan = _final_plan(p)
    items = [(f"{s['name']}.{i}", l["en"]) for s in plan["scenes"] for i, l in enumerate(s["lines"])]
    my = {}
    for k in range(0, len(items), 60):  # in batches, so a long video never runs out of room
        part = items[k:k + 60]
        res = ai.json_of(ai.call(prompts.TRANSLATE_SYSTEM, prompts.TRANSLATE_PROMPT.format(
            lines="\n".join(f"{i}: {t}" for i, t in part)), meter=meter, schema=prompts.TRANSLATE_SCHEMA,
            max_tokens=32000, effort="low"))
        my.update({x["id"]: x["my"] for x in res["lines"]})
    missing = [i for i, _ in items if not my.get(i)]
    if missing:
        log(f"  {len(missing)} lines came back without Burmese; they'll show English only")
    log(f"  {len(items) - len(missing)} lines translated")
    return {"my": my}


SVG_BAD = re.compile(r"<\s*(script|foreignObject|iframe|object|embed|image|use)\b[^>]*>(.*?<\s*/\s*\1\s*>)?", re.I | re.S)


def clean_svg(svg):
    """Keep only a safe, self-contained SVG (no scripts, event handlers, external links or images)."""
    m = re.search(r"<svg\b.*</svg>", svg or "", re.S | re.I)
    if not m:
        return ""
    s = m.group(0)
    s = SVG_BAD.sub("", s)
    s = re.sub(r"\son[a-z]+\s*=\s*(\"[^\"]*\"|'[^']*')", "", s, flags=re.I)
    s = re.sub(r"(href|xlink:href)\s*=\s*(\"(?!#)[^\"]*\"|'(?!#)[^']*')", "", s, flags=re.I)
    s = re.sub(r"url\(\s*['\"]?(?!#)[^)]*\)", "none", s, flags=re.I)
    s = re.sub(r"@import[^;]*;", "", s, flags=re.I)
    if not re.search(r"viewBox", s[:400]):
        s = s.replace("<svg", "<svg viewBox='0 0 1920 1080'", 1)
    s = re.sub(r"<svg\b", "<svg preserveAspectRatio='xMidYMid slice'", s, count=1) if "preserveAspectRatio" not in s[:400] else s
    return s


def step_drawings(p, meter, log):
    plan = _final_plan(p)
    out = {}
    for s in plan["scenes"]:
        if s["kind"] != "drawing":
            continue
        context = " ".join(l["en"] for l in s["lines"])[:600]
        svg = ""
        for attempt in range(2):
            msg = ai.call(prompts.DRAW_SYSTEM, prompts.DRAW_PROMPT.format(brief=s["drawing_brief"], context=context),
                          meter=meter, max_tokens=24000, effort="medium")
            svg = clean_svg(ai.text_of(msg))
            if len(svg) > 400:
                break
        out[s["name"]] = svg
        log(f"  drew '{s['name']}' ({len(svg) // 1024} KB)" if svg else f"  could not draw '{s['name']}': a photo will be used")
    return {"svg": out}


def step_photos(p, meter, log):
    plan = _final_plan(p)
    ep_dir = project_dir(p["id"]) / "episode"
    img = ep_dir / "images"
    used = photos.UsedPhotos(exclude_project=project_dir(p["id"]))
    try:  # "Find other photos": the ones this video had before count as used too
        for c in json.loads((img / "credits.json").read_text(encoding="utf-8")).values():
            used.titles.add(photos._norm_title(c["title"]))
    except (OSError, ValueError, KeyError):
        pass
    log(f"  {len(used.sha)} photos from older videos will be skipped")
    credits, missing = {}, []
    svgs = p["results"].get("drawings", {}).get("svg", {})
    wants = [(s["name"], s["photo_queries"]) for s in plan["scenes"]
             if s["kind"] in ("hook", "story", "timeline") or (s["kind"] == "drawing" and not svgs.get(s["name"]))]
    topic = plan["title"]
    for name, queries in wants:
        c = photos.fetch_photo(queries + [topic], img / f"{name}.jpg", used, log=log)
        if c:
            credits[name] = c
        else:
            missing.append(name)
        time.sleep(0.5)  # be gentle with Wikimedia
    th = photos.fetch_photo(plan["thumbnail"]["photo_queries"] + [topic], img / "thumbnail_bg.jpg", used, log=log)
    if th:
        credits["thumbnail_bg"] = th
    (img / "credits.json").parent.mkdir(parents=True, exist_ok=True)
    (img / "credits.json").write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
    log(f"  {len(credits)} new photos" + (f"; no photo found for: {', '.join(missing)} (plain background)" if missing else ""))
    return {"credits": credits, "missing": missing}


# ---------------------------------------------------------------- the episode.json the pipeline builds from
def _beat(b):
    k = b["kind"]
    d = {}
    if k == "big":
        d = {"big": b["text"]}
    elif k == "value":
        d = {"value": b["text"], "label": b["label"]}
    elif k == "count":
        d = {"count": int(round(b["number"])), "pre": b["prefix"], "suf": b["suffix"], "label": b["label"]}
    elif k == "quote":
        d = {"quote": b["text"], "who": b["who"]}
    elif k == "table":
        d = {"table": {"head": b["head"], "rows": b["rows"][:6]}, "title": b["text"] or b["label"]}
    elif k == "line" and len(b["points"]) >= 2:
        d = {"line": {"points": [[q["x"], q["y"]] for q in b["points"]], "unit": b["unit"]}, "title": b["text"] or b["label"]}
    elif k == "bars" and b["bars"]:
        cols = ["gold", "teal", "blue", "red", "green"]
        d = {"bars": [[x["label"], x["text"], max(x["value"], 0.0001), cols[i % 5]] for i, x in enumerate(b["bars"][:5])]}
    else:
        d = {"big": b.get("text") or b.get("label") or "…"}
    if b.get("ref"):
        d["ref"] = b["ref"]
    return d


def build_episode(p):
    plan = _final_plan(p)
    my = p["results"].get("translate", {}).get("my", {})
    svgs = p["results"].get("drawings", {}).get("svg", {})
    credits = p["results"].get("photos", {}).get("credits", {})
    req = p["request"]

    def bg(name, dim=.4):
        c = credits.get(name)
        if not c:
            return None
        return {"src": f"images/{name}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}

    scenes, index = [], {}
    for s in plan["scenes"]:
        lines = []
        for i, l in enumerate(s["lines"]):
            d = {"en": l["en"], "my": my.get(f"{s['name']}.{i}", "")}
            lines.append(d)
        k = s["kind"]
        if k == "drawing" and not svgs.get(s["name"]):
            k = "story"
            s = dict(s, beats=s["beats"] or [{"kind": "big", "text": s.get("heading") or "…", "label": "", "ref": ""}])
        if k == "hook":
            sc = {"type": "hook", "brand": False, "plain": True, "kicker": s["kicker"], "big": s["big"] or s["heading"],
                  "sub": s["sub"], "size": 112, "size_v": 88, "lines": lines}
            b = bg(s["name"], .45)
        elif k == "worldmap":
            m = s["map"]
            sc = {"type": "worldmap", "heading": s["heading"], "kicker": s["kicker"], "lines": lines,
                  "focus": m["focus"] if len(m["focus"]) == 4 else None, "highlight": m["highlight"],
                  "markers": m["markers"], "route": m["route"]}
            b = None
        elif k == "timeline":
            items = s["timeline"] or [{"date": "", "text": s["heading"]}]
            sc = {"type": "timeline", "heading": s["heading"], "kicker": s["kicker"] or "Timeline",
                  "items": items, "reveal": len(items) > 1, "lines": lines}
            b = bg(s["name"], .25)
        elif k == "drawing":
            sc = {"type": "drawing", "svg": svgs[s["name"]], "heading": s["heading"], "kicker": s["kicker"], "lines": lines}
            b = None
        else:
            beats = [_beat(x) for x in s["beats"]] or [{"big": s["heading"] or s["big"] or "…"}]
            sc = {"type": "story", "reveal": True, "items": beats, "lines": lines}
            b = bg(s["name"], .38)
        if b:
            sc["bg"] = b
        if s.get("chapter_label"):
            sc["chapter_label"] = s["chapter_label"]
        index[s["name"]] = len(scenes)
        scenes.append(sc)
    scenes[0].setdefault("chapter_label", "Intro")

    shorts = []
    for i, sh in enumerate(plan["shorts"], 1):
        idx = sorted({index[n] for n in sh["scenes"] if n in index})
        words = 0
        keep = []
        for j in idx:  # keep each short under about 75 seconds (2.5 words a second)
            w = sum(len(l["en"].split()) for l in scenes[j]["lines"])
            if keep and words + w > 190:
                break
            keep.append(j)
            words += w
        tags = [t if t.startswith("#") else "#" + re.sub(r"\s+", "", t) for t in sh["hashtags"]]
        shorts.append({"id": f"short-{i:02d}-{slug(re.sub(r'[*]', '', sh['hook']), 24)}", "hook": sh["hook"], "scenes": keep,
                       "caption": sh["caption"], "hashtags": tags})

    facts = {f["id"]: f for f in p["results"]["research"]["brief"]["facts"]}
    used_ids = {fid for s in plan["scenes"] for l in s["lines"] for fid in l["facts"]}
    src, seen = [], set()
    for fid in sorted(used_ids, key=lambda x: int(re.sub(r"\D", "", x) or 0)):
        f = facts.get(fid)
        if f and (f["source_title"], f["source_url"]) not in seen:
            seen.add((f["source_title"], f["source_url"]))
            src.append(f"{f['source_title']}. {f['source_url']}".strip(". "))
    for bk in p["results"]["research"]["brief"]["reading"][:6]:
        src.append(f"Further reading: {bk['author']}, {bk['title']} ({bk['year']}).")

    hashtags = [t if t.startswith("#") else "#" + re.sub(r"\s+", "", t) for t in plan["hashtags"]]
    th = plan["thumbnail"]
    ep = {
        "id": p["id"], "title": plan["title"],
        "channel_html": "RBS <b>· Research Based Story</b>",
        "short_endcard_title": plan["title"], "short_cta": "Full story on our channel",
        "theme": "rbs", "author_intro": False, "standard_outro": False,
        "music": {"style": "pulse", "level_lufs": -28},
        "burn_english_long": True,
        # pop-style subtitles: short phrases, English above bold Burmese, quick zoom in and out
        "subtitle_pop": True, "subtitle_my_bold": True, "subtitle_chunk": 30, "subtitle_en_chunk": 42,
        "subtitle_scale": 1.2, "subtitle_my_scale": 1.8,
        "ai_voice": VOICES.get(req.get("voice"), VOICES["documentary"]),
        "people": {}, "scenes": scenes, "shorts": shorts,
        "thumbnail": {"kicker": th["kicker"] or "RBS", "text": th["headline"] or plan["title"], "size": 120},
        "sources": src + ["Photos: Wikimedia Commons (see the credits). Maps: Natural Earth. Animations and music: original."],
        "upload": {"titles": plan["titles"] or [plan["title"]], "description": plan["description"] +
                   "\n\nEnglish narration · English and Burmese subtitles (မြန်မာစာတန်းထိုး)",
                   "footer": "Narration: AI voice. Research and script: AI-assisted and fact-checked against the sources above. "
                             "Visuals: openly licensed photos (Wikimedia Commons), original maps and animations.",
                   "tags": plan["tags"], "hashtags": hashtags},
    }
    if credits.get("thumbnail_bg"):
        ep["thumbnail"]["bg"] = bg("thumbnail_bg", .1)
    elif scenes[0].get("bg"):
        ep["thumbnail"]["bg"] = dict(scenes[0]["bg"], dim=.1)
    return ep


def step_episode(p, meter, log):
    ep = build_episode(p)
    d = project_dir(p["id"]) / "episode"
    d.mkdir(parents=True, exist_ok=True)
    (d / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(l["en"].split()) for s in ep["scenes"] for l in s["lines"])
    log(f"  episode saved: {len(ep['scenes'])} scenes, about {words / 150:.1f} min, {len(ep['shorts'])} shorts")
    return {"path": str(d / "episode.json")}


def step_video(p, meter, log):
    missing = check_tools()
    if missing:
        raise ai.StudioError("This computer can't make videos yet: " + "; ".join(m["fix"] for m in missing))
    ep_dir = project_dir(p["id"]) / "episode"
    cmd = [sys.executable, "-u", str(config.PIPELINE_DIR / "build.py"), str(ep_dir), "--out-root", str(config.STUDIO_OUTPUT_DIR)]
    import os
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")  # Burmese text everywhere, also on Windows
    proc = subprocess.Popen(cmd, cwd=str(config.ROOT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, encoding="utf-8", errors="replace", bufsize=1, env=env)
    tail = []
    last = 0
    for line in proc.stdout:
        line = line.rstrip()
        for part in line.split("\r"):
            part = part.strip()
            if not part:
                continue
            tail = (tail + [part])[-30:]
            if time.time() - last > 2 or not part.startswith("  voice"):
                log("  " + part[:300])
                last = time.time()
    if proc.wait() != 0:
        raise ai.StudioError("Making the video failed. The last messages were:\n" + "\n".join(tail[-12:]))
    out = config.STUDIO_OUTPUT_DIR / p["id"]
    files = sorted(x.name for x in out.glob("*.mp4"))
    log(f"  made: {', '.join(files)}")
    return {"out": str(out), "files": files}


# ---------------------------------------------------------------- is this computer ready to make videos?
def _which(name):
    import shutil
    return shutil.which(name)


def check_tools():
    missing = []
    if not _which("ffmpeg") or not _which("ffprobe"):
        missing.append({"what": "ffmpeg", "fix": "install ffmpeg (run setup-studio.bat)"})
    if not _which("node"):
        missing.append({"what": "node", "fix": "install Node.js (run setup-studio.bat)"})
    elif subprocess.run(["node", "-e", "require('playwright')"], cwd=str(config.PIPELINE_DIR),
                        capture_output=True).returncode != 0:
        missing.append({"what": "playwright", "fix": "install the video renderer (run setup-studio.bat)"})
    try:
        import kokoro_onnx  # noqa: F401
        import soundfile  # noqa: F401
    except Exception:
        missing.append({"what": "kokoro", "fix": "install the AI voice (run setup-studio.bat)"})
    return missing
