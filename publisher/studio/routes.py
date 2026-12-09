"""Studio pages and API: /studio, /api/studio/..."""
import json
import os

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field

from .. import config
from . import ai, prompts, steps

router = APIRouter()
STATIC = config.HERE / "static"


class NewVideo(BaseModel):
    topic: str = Field(min_length=3, max_length=4000)
    direction: str = Field("", max_length=4000)
    minutes: int = Field(7, ge=5, le=10)
    guides: str = Field("", max_length=12000)
    voice: str = "documentary"
    pause_after_script: bool = False


class Edits(BaseModel):
    lines: dict = {}  # "scene_name.index" -> {"en": ..., "my": ...}


def _load(pid):
    try:
        return steps.load(pid)
    except (ValueError, FileNotFoundError):
        raise HTTPException(404, "No such Studio project")


@router.get("/studio", response_class=HTMLResponse)
def studio_page():
    return FileResponse(STATIC / "studio.html")


@router.get("/api/studio/setup")
def setup():
    key = bool(os.environ.get("ANTHROPIC_API_KEY", "").strip())
    return {"claude_key": key, "missing": steps.check_tools(), "model": config.STUDIO_MODEL,
            "guide": prompts.RBS_GUIDE, "voices": list(steps.VOICES)}


@router.get("/api/studio/projects")
def projects():
    return [dict(p, running=steps.is_running(p["id"])) for p in steps.list_projects()]


@router.post("/api/studio/projects")
def create(body: NewVideo):
    p = steps.new_project(body.model_dump())
    steps.start(p["id"], until="episode" if body.pause_after_script else None)
    return {"id": p["id"]}


@router.get("/api/studio/projects/{pid}")
def project(pid: str):
    p = _load(pid)
    p["running"] = steps.is_running(pid)
    p["cost_usd"] = ai.Meter(p["cost"]).dollars
    p["steps"] = [{"id": s, "label": steps.LABELS[s], "done": s in p["results"], "current": p.get("step") == s}
                  for s in steps.STEPS]
    p.pop("results", None)  # big; the review data comes from /review
    return p


@router.get("/api/studio/projects/{pid}/review")
def review(pid: str):
    p = _load(pid)
    r = p["results"]
    out = {"id": pid, "title": p.get("title"), "request": p["request"]}
    if "research" in r:
        out["brief"] = r["research"]["brief"]
        out["pages_read"] = len(r["research"].get("pages", {}))
    if "factcheck" in r:
        out["factcheck"] = r["factcheck"]["report"]
    if "script" in r:
        plan = steps._final_plan(p)
        my = r.get("translate", {}).get("my", {})
        out["plan"] = {"title": plan["title"], "titles": plan["titles"], "thumbnail": plan["thumbnail"],
                       "description": plan["description"], "shorts": plan["shorts"],
                       "scenes": [{"name": s["name"], "kind": s["kind"], "heading": s["heading"] or s["big"],
                                   "chapter": s["chapter_label"],
                                   "beats": [steps._beat_text(b) for b in s["beats"]],
                                   "photo": r.get("photos", {}).get("credits", {}).get(s["name"]),
                                   "lines": [{"key": f"{s['name']}.{i}", "en": l["en"], "my": my.get(f"{s['name']}.{i}", ""),
                                              "facts": l["facts"]} for i, l in enumerate(s["lines"])]}
                                  for s in plan["scenes"]]}
    if "video" in r:
        out["videos"] = r["video"]["files"]
        out["thumbnail"] = (config.STUDIO_OUTPUT_DIR / pid / "thumbnail.jpg").exists()
    return out


@router.post("/api/studio/projects/{pid}/run")
def run(pid: str, from_step: str = "", until: str = ""):
    p = _load(pid)
    if from_step and from_step not in steps.STEPS:
        raise HTTPException(400, "unknown step")
    if not from_step and p.get("status") == "failed" and p.get("step"):
        from_step = p["step"]
    if not steps.start(pid, from_step or None, until or None):
        raise HTTPException(409, "This video is already being made")
    return {"ok": True}


@router.post("/api/studio/projects/{pid}/edit")
def edit(pid: str, body: Edits):
    """Save narration/subtitle changes, then remake the episode and the video."""
    if steps.is_running(pid):
        raise HTTPException(409, "Wait until the current step has finished")
    p = _load(pid)
    if "script" not in p["results"]:
        raise HTTPException(400, "There is no script yet")
    plan = steps._final_plan(p)
    by = {s["name"]: s for s in plan["scenes"]}
    my = p["results"].setdefault("translate", {"my": {}}).setdefault("my", {})
    changed = 0
    for key, val in body.lines.items():
        name, _, idx = key.rpartition(".")
        s = by.get(name)
        if not s or not idx.isdigit() or int(idx) >= len(s["lines"]):
            continue
        en, mm = (val.get("en") or "").strip(), (val.get("my") or "").strip()
        if en and en != s["lines"][int(idx)]["en"]:
            s["lines"][int(idx)]["en"] = en
            changed += 1
        if mm != my.get(key, ""):
            my[key] = mm
            changed += 1
    if "factcheck" in p["results"]:
        p["results"]["factcheck"]["plan"] = plan
    else:
        p["results"]["script"]["plan"] = plan
    p["log"].append(f"You edited {changed} subtitle/narration text(s).")
    steps.save(p)
    if changed:
        steps.start(pid, "episode")
    return {"changed": changed}


@router.delete("/api/studio/projects/{pid}")
def delete(pid: str):
    import shutil
    if steps.is_running(pid):
        raise HTTPException(409, "Wait until the current step has finished")
    d = steps.project_dir(pid)
    if d.exists():
        shutil.rmtree(d)
    out = config.STUDIO_OUTPUT_DIR / pid
    if out.exists():
        shutil.rmtree(out)
    return {"ok": True}


@router.get("/api/studio/projects/{pid}/file/{name}")
def output_file(pid: str, name: str):
    steps.project_dir(pid)  # validates the id
    if "/" in name or "\\" in name or name.startswith("."):
        raise HTTPException(404)
    f = config.STUDIO_OUTPUT_DIR / pid / name
    if f.suffix.lower() not in (".mp4", ".jpg", ".png", ".srt", ".md") or not f.exists():
        raise HTTPException(404)
    return FileResponse(f)


@router.get("/api/studio/projects/{pid}/episode.json")
def episode_json(pid: str):
    f = steps.project_dir(pid) / "episode" / "episode.json"
    if not f.exists():
        raise HTTPException(404)
    return json.loads(f.read_text(encoding="utf-8"))
