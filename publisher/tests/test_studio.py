"""Studio tests: Claude and Wikimedia are replaced by fakes, so these run offline and cost nothing."""
import json
import types

import pytest
from fastapi.testclient import TestClient

from publisher import config
from publisher.studio import ai, photos, prompts, steps


def B(kind, text="", **kw):
    b = {"kind": kind, "text": text, "label": "", "number": 0, "prefix": "", "suffix": "", "who": "", "ref": "",
         "head": [], "rows": [], "points": [], "unit": "", "bars": []}
    b.update(kw)
    return b


def S(name, kind, lines, **kw):
    s = {"name": name, "kind": kind, "chapter_label": "", "kicker": "", "heading": "", "big": "", "sub": "",
         "photo_queries": ["q"], "beats": [], "map": {"focus": [], "highlight": [], "markers": [], "route": []},
         "timeline": [], "drawing_brief": "", "lines": [{"en": l, "facts": ["F1"]} for l in lines]}
    s.update(kw)
    return s


BRIEF = {"summary": "s", "angle": "a",
         "facts": [{"id": "F1", "fact": "21 people died", "source_title": "Dark Tide", "source_url": "https://ex.org/a",
                    "source_kind": "book", "confidence": "established"}],
         "myths": [], "open_questions": [], "places": [], "numbers": [],
         "reading": [{"title": "Dark Tide", "author": "Puleo", "year": "2003", "kind": "book"}]}
PLAN = {"title": "The Flood", "titles": ["T1"], "thumbnail": {"headline": "A WAVE|OF SYRUP", "kicker": "1919", "photo_queries": ["x"]},
        "scenes": [S("Open!", "hook", ["Hook line?"], big="A *wave*"),
                   S("where", "worldmap", ["Boston."], map={"focus": [-80, 35, -60, 48], "highlight": [{"country": "USA", "color": "gold"}],
                                                            "markers": [], "route": []}),
                   S("nums", "story", ["21 died.", "Big tank."], beats=[B("count", number=21, label="dead"), B("big", "x"), B("big", "too many")]),
                   S("draw", "drawing", ["Imagine."], drawing_brief="tank"),
                   S("end", "story", ["What do you think?"], beats=[B("bars", bars=[{"label": "a", "text": "1", "value": 1}])])],
        "shorts": [{"hook": "A *wave*", "scenes": ["open", "nums", "ghost"], "caption": "c", "hashtags": ["history"]}],
        "description": "d", "tags": ["t"], "hashtags": ["#H"]}


def fake_call(system, prompt, *, meter, tools=None, schema=None, collect=None, **kw):
    meter.data["input"] += 1000
    meter.data["output"] += 100
    if tools:
        text = "notes"
    elif schema is prompts.BRIEF_SCHEMA:
        text = json.dumps(BRIEF)
    elif schema is prompts.PLAN_SCHEMA:
        text = json.dumps(PLAN)
    elif schema is prompts.CHECK_SCHEMA:
        text = json.dumps({"verdict": "fixed", "summary": "", "issues": [
            {"scene": "nums", "target": "line", "index": 0, "problem": "p", "severity": "low", "original": "21 died.", "fixed": "21 people died."},
            {"scene": "nope", "target": "line", "index": 0, "problem": "p", "severity": "low", "original": "", "fixed": "x"}]})
    elif schema is prompts.TRANSLATE_SCHEMA:
        ids = [l.split(":")[0] for l in prompt.splitlines() if ":" in l and "." in l.split(":")[0]]
        text = json.dumps({"lines": [{"id": i, "my": "မြန်မာ " + i} for i in ids]})
    else:
        text = "Here you go:\n<svg xmlns='http://www.w3.org/2000/svg'><script>bad()</script><rect onclick='x()' width='9'/>" \
               "<image href='http://evil/x.png'/><circle fill='url(#g)'/>" + "<g/>" * 120 + "</svg>"
    msg = types.SimpleNamespace(content=[types.SimpleNamespace(type="text", text=text, to_dict=lambda: {"type": "text"})])
    if collect is not None:
        collect.append(msg)
    return msg


@pytest.fixture
def studio(monkeypatch):
    monkeypatch.setattr(ai, "call", fake_call)
    monkeypatch.setattr(photos, "fetch_photo", lambda queries, dest, used, **kw: (
        dest.parent.mkdir(parents=True, exist_ok=True), dest.write_bytes(b"jpg"),
        {"title": "File:X.jpg", "short": "A, CC BY 4.0", "full": "X by A, CC BY 4.0"})[-1])
    monkeypatch.setattr(photos, "UsedPhotos", lambda **kw: types.SimpleNamespace(sha=set(), titles=set()))
    monkeypatch.setattr(steps, "check_tools", lambda: [])
    return steps


def run_until(pid, until):
    steps.start(pid, until=until)
    for _ in range(200):
        if not steps.is_running(pid):
            break
        import time
        time.sleep(0.05)
    return steps.load(pid)


def test_clean_svg_removes_unsafe_parts():
    out = steps.clean_svg("x <svg><script>alert(1)</script><a href='http://x'><rect onload=\"y()\" fill=\"url(http://x)\"/></a>"
                          "<foreignObject><div/></foreignObject></svg> y")
    assert out.startswith("<svg") and out.endswith("</svg>")
    for bad in ("script", "onload", "http://", "foreignObject"):
        assert bad not in out
    assert steps.clean_svg("no svg here") == ""


def test_whole_studio_flow_writes_a_valid_episode(studio):
    p = steps.new_project({"topic": "The Great Molasses Flood", "direction": "", "minutes": 5, "guides": "",
                           "voice": "george", "pause_after_script": True})
    p = run_until(p["id"], "episode")
    assert p["status"] == "paused", p.get("error")
    r = p["results"]
    assert r["research"]["brief"]["facts"][0]["source_opened"] is False
    plan = r["factcheck"]["plan"]
    assert plan["scenes"][0]["name"] == "open"
    assert plan["scenes"][2]["lines"][0]["en"] == "21 people died."  # the fact-check fix was applied
    assert len(plan["scenes"][2]["beats"]) == 2  # never more beats than lines
    assert plan["shorts"][0]["scenes"] == ["open", "nums"]  # unknown scene names dropped
    ep = json.loads((steps.project_dir(p["id"]) / "episode" / "episode.json").read_text(encoding="utf-8"))
    types_ = [s["type"] for s in ep["scenes"]]
    assert types_ == ["hook", "worldmap", "story", "drawing", "story"]
    assert ep["scenes"][3]["svg"].startswith("<svg") and "script" not in ep["scenes"][3]["svg"]
    assert ep["scenes"][2]["lines"][0]["my"].startswith("မြန်မာ")
    assert ep["subtitle_pop"] and ep["theme"] == "rbs" and ep["ai_voice"]["voice"] == "george"
    assert ep["shorts"][0]["scenes"] == [0, 2] and ep["shorts"][0]["hashtags"] == ["#history"]
    assert ep["thumbnail"]["bg"]["src"] == "images/thumbnail_bg.jpg"
    assert any("Dark Tide" in s for s in ep["sources"])
    assert p["cost"]["input"] > 0


def test_studio_api_and_edit(studio):
    from publisher.web import app
    c = TestClient(app)
    assert c.get("/studio").status_code == 200
    assert "guide" in c.get("/api/studio/setup").json()
    r = c.post("/api/studio/projects", json={"topic": "x"})
    assert r.status_code == 422  # too short
    pid = c.post("/api/studio/projects", json={"topic": "Molasses flood", "minutes": 6, "pause_after_script": True}).json()["id"]
    for _ in range(200):
        if not steps.is_running(pid):
            break
        import time
        time.sleep(0.05)
    assert c.get(f"/api/studio/projects/{pid}").json()["status"] == "paused"
    rev = c.get(f"/api/studio/projects/{pid}/review").json()
    key = rev["plan"]["scenes"][2]["lines"][1]["key"]
    assert c.post(f"/api/studio/projects/{pid}/edit", json={"lines": {key: {"en": "A huge tank.", "my": "ကြီး"}}}).json()["changed"] == 2
    for _ in range(200):
        if not steps.is_running(pid):
            break
        import time
        time.sleep(0.05)
    p = steps.load(pid)
    assert "video" in p["results"]  # the edit remade the episode and the video (video tools faked away below)
    ep = json.loads((steps.project_dir(pid) / "episode" / "episode.json").read_text(encoding="utf-8"))
    assert ep["scenes"][2]["lines"][1] == {"en": "A huge tank.", "my": "ကြီး"}
    assert any(x["id"] == pid for x in c.get("/api/studio/projects").json())
    assert c.delete(f"/api/studio/projects/{pid}").json()["ok"]
    assert c.get(f"/api/studio/projects/{pid}").status_code == 404
    assert c.get("/api/studio/projects/..%2Fx").status_code == 404


@pytest.fixture(autouse=True)
def no_real_build(monkeypatch):
    def fake_video(p, meter, log):
        out = config.STUDIO_OUTPUT_DIR / p["id"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "long.mp4").write_bytes(b"\0")
        return {"out": str(out), "files": ["long.mp4"]}
    monkeypatch.setattr(steps, "step_video", fake_video)


def test_studio_output_shows_in_publisher(studio):
    from publisher import episodes
    out = config.STUDIO_OUTPUT_DIR / "rbs-test-ep"
    out.mkdir(parents=True, exist_ok=True)
    (out / "long.mp4").write_bytes(b"\0")
    (out / "upload.json").write_text(json.dumps({"id": "rbs-test-ep", "title": "Studio ep", "titles": ["Studio ep"],
                                                 "description": "", "tags": [], "hashtags": [], "shorts": []}))
    assert any(e["id"] == "rbs-test-ep" for e in episodes.list_episodes())
    assert episodes.resolve_video("rbs-test-ep", "long.mp4") == (out / "long.mp4").resolve()
