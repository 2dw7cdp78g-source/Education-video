// RBS Studio: start a video, watch it being made, review, edit, and send it to the Publisher.
const $ = (s) => document.querySelector(s);
function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") el.className = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (v === true) el.setAttribute(k, "");
    else if (v !== false && v != null) el.setAttribute(k, v);
  }
  for (const kid of kids.flat()) if (kid != null) el.append(kid);
  return el;
}
async function api(path, opts = {}) {
  const res = await fetch(path, { ...opts, headers: opts.body ? { "Content-Type": "application/json" } : {} });
  if (res.status === 401) { location.href = "/login"; throw new Error("Sign in first"); }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail ? (typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail)) : `Error ${res.status}`);
  return data;
}
function flash(msg, bad = false) {
  const f = $("#flash"); f.textContent = msg; f.hidden = false; f.className = "flash" + (bad ? " bad" : "");
  clearTimeout(flash.t); flash.t = setTimeout(() => (f.hidden = true), 8000);
}
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* private window */ } },
};

let setup = null, current = null, poll = null, edits = {};

// ---------------------------------------------------------------- setup check
async function loadSetup() {
  setup = await api("/api/studio/setup");
  const g = $("#guides");
  g.value = store.get("rbs-guides") || setup.guide;
  g.addEventListener("input", () => store.set("rbs-guides", g.value));
  $("#resetguide").addEventListener("click", (e) => { e.preventDefault(); g.value = setup.guide; store.set("rbs-guides", g.value); });
  const tips = [];
  if (!setup.claude_key)
    tips.push(h("li", {}, "Claude key: open ", h("code", {}, "publisher\\.env"), " in Notepad and paste your key after ",
      h("code", {}, "ANTHROPIC_API_KEY="), " (get one at console.anthropic.com → API keys). Save, close the black window and start the app again. ",
      h("span", { class: "muted" }, "If you signed in with `ant auth login` instead, you can ignore this.")));
  if (setup.missing.length)
    tips.push(h("li", {}, "Video tools: close the app, double-click ", h("b", {}, "setup-studio.bat"),
      " in the app folder once (it installs Node.js, ffmpeg, the video renderer and the AI voice), then start the app again. Missing now: ",
      setup.missing.map(m => m.what).join(", ") + "."));
  $("#setup").hidden = tips.length === 0;
  $("#setup-body").replaceChildren(h("ol", {}, tips),
    h("p", { class: "muted small" }, "You can still research and write a script without the video tools; the video is made when they're ready."));
}

// ---------------------------------------------------------------- new video
$("#go").addEventListener("click", async () => {
  const topic = $("#topic").value.trim();
  if (topic.length < 3) { flash("Write your prompt first.", true); $("#topic").focus(); return; }
  $("#go").disabled = true;
  try {
    const r = await api("/api/studio/projects", { method: "POST", body: JSON.stringify({
      topic, direction: $("#direction").value.trim(), minutes: +$("#minutes").value, guides: $("#guides").value,
      voice: $("#voice").value, pause_after_script: $("#pause").checked }) });
    $("#topic").value = ""; $("#direction").value = "";
    await loadProjects();
    open(r.id);
  } catch (e) { flash(e.message, true); }
  finally { $("#go").disabled = false; }
});

// ---------------------------------------------------------------- project list
const STATUS = { queued: "waiting", working: "being made", paused: "script ready", ready: "ready to check", failed: "stopped" };
async function loadProjects() {
  const list = await api("/api/studio/projects");
  const box = $("#projects");
  if (!list.length) { box.replaceChildren(h("p", { class: "muted" }, "No Studio videos yet.")); return; }
  box.replaceChildren(...list.map(p => h("div", { class: "pj", onclick: () => open(p.id) },
    h("div", {}, h("b", {}, p.title || p.topic), h("div", { class: "muted small" }, `${p.created.replace("T", " ")} · ${p.topic}`)),
    h("span", { class: "pill " + (p.running ? "working" : p.status) }, p.running ? "being made" : (STATUS[p.status] || p.status)))));
}

// ---------------------------------------------------------------- one project
async function open(id) {
  current = id; edits = {};
  $("#proj").hidden = false;
  $("#p-review").hidden = true;
  await refresh(true);
  $("#proj").scrollIntoView({ behavior: "smooth" });
}
$("#p-close").addEventListener("click", () => { current = null; $("#proj").hidden = true; clearTimeout(poll); });

async function refresh(first = false) {
  clearTimeout(poll);
  if (!current) return;
  let p;
  try { p = await api(`/api/studio/projects/${current}`); } catch (e) { flash(e.message, true); return; }
  $("#p-title").textContent = p.title || "New video";
  $("#p-topic").textContent = `Prompt: ${p.request.topic}` + (p.request.direction ? ` · Direction: ${p.request.direction}` : "") +
    ` · ${p.request.minutes} min`;
  $("#p-steps").replaceChildren(...p.steps.map(s => h("li", { class: s.done ? "done" : (s.current && p.running ? "current" : "") }, s.label)));
  $("#p-cost").textContent = `Claude cost so far: about $${p.cost_usd.toFixed(2)} (${p.cost.searches} web searches)`;
  $("#p-log").textContent = p.log.slice(-60).join("\n");
  $("#p-error").hidden = !(p.status === "failed" && p.error);
  $("#p-error").textContent = p.error || "";
  const acts = [];
  if (!p.running && p.status === "failed") acts.push(h("button", { class: "primary", onclick: () => run() }, "Try again"));
  if (!p.running && p.status === "paused") acts.push(h("button", { class: "primary", onclick: () => run() }, "Looks good: make the video"));
  if (!p.running && p.status === "ready") {
    acts.push(h("a", { class: "navlink", href: `/?episode=${encodeURIComponent(p.id)}` }, "Approve: open in Publisher"));
    acts.push(h("button", { onclick: () => run("photos") }, "Find other photos and remake"));
  }
  if (!p.running && ["ready", "paused", "failed"].includes(p.status) && p.steps.some(s => s.done))
    acts.push(h("button", { onclick: () => { if (confirm("Start again from the research? This costs another $1-3.")) run("research"); } }, "Redo from research"));
  if (!p.running) acts.push(h("button", { class: "link", onclick: del }, "Delete"));
  $("#p-actions").replaceChildren(...acts);
  if (p.running) poll = setTimeout(refresh, 3000);
  const reviewable = p.steps.find(s => s.id === "script")?.done;
  if (reviewable && (first || !p.running || refresh.lastStatus !== p.status + p.step)) await loadReview();
  refresh.lastStatus = p.status + p.step;
  if (!p.running) loadProjects();
}

async function run(from = "") {
  try {
    await api(`/api/studio/projects/${current}/run?from_step=${from}`, { method: "POST" });
    refresh();
  } catch (e) { flash(e.message, true); }
}

async function del() {
  if (!confirm("Delete this Studio video and its files?")) return;
  await api(`/api/studio/projects/${current}`, { method: "DELETE" });
  $("#proj").hidden = true; current = null; loadProjects();
}

// ---------------------------------------------------------------- review
document.querySelectorAll("#p-review .tab").forEach(t => t.addEventListener("click", () => {
  document.querySelectorAll("#p-review .tab").forEach(x => x.classList.toggle("active", x === t));
  for (const k of ["script", "check", "sources", "upload"]) $("#t-" + k).hidden = t.dataset.tab !== k;
}));

async function loadReview() {
  const r = await api(`/api/studio/projects/${current}/review`);
  $("#p-review").hidden = false;
  const f = (name) => `/api/studio/projects/${current}/file/${name}?t=${Date.now()}`;
  const vids = [];
  if (r.videos) {
    for (const v of r.videos.filter(n => n === "long.mp4").concat(r.videos.filter(n => n.startsWith("short-"))))
      vids.push(h("figure", {}, h("video", { src: f(v), controls: true, preload: "metadata" }), h("figcaption", {}, v)));
    if (r.thumbnail) vids.push(h("figure", {}, h("img", { src: f("thumbnail.jpg"), alt: "Thumbnail" }), h("figcaption", {}, "thumbnail.jpg")));
  }
  $("#p-videos").replaceChildren(vids.length ? h("div", { class: "vids" }, vids) :
    h("p", { class: "muted" }, "The videos appear here when they're made."));
  renderScript(r); renderCheck(r); renderSources(r); renderUpload(r);
}

function renderScript(r) {
  const box = $("#t-script");
  if (!r.plan) { box.replaceChildren(h("p", { class: "muted" }, "No script yet.")); return; }
  const scenes = r.plan.scenes.map(s => h("div", { class: "scene" },
    h("div", { class: "kind" }, s.kind + (s.chapter ? ` · chapter: ${s.chapter}` : "")),
    h("h3", {}, (s.heading || s.name).replace(/\*/g, "")),
    s.beats.length ? h("div", { class: "beats" }, "On screen: " + s.beats.join(" · ")) : null,
    s.photo ? h("div", { class: "facts" }, "Photo: " + s.photo.full) : null,
    ...s.lines.map(l => h("div", { class: "ln" },
      h("textarea", { oninput: (e) => mark(l.key, "en", e.target.value, l) }, l.en),
      h("textarea", { class: "my", oninput: (e) => mark(l.key, "my", e.target.value, l), placeholder: "(Burmese subtitle)" }, l.my),
      l.facts.length ? h("div", { class: "facts" }, "Facts: " + l.facts.join(", ")) : null))));
  const save = h("button", { class: "primary", onclick: saveEdits }, "Save my changes and remake the video");
  box.replaceChildren(h("p", { class: "muted small" }, "Left: English narration (spoken and subtitled). Right: Burmese subtitle. Edit any line, then save."),
    ...scenes, h("div", { class: "sticky-save" }, save));
}
function mark(key, lang, value, l) {
  edits[key] = edits[key] || { en: l.en, my: l.my };
  edits[key][lang] = value;
}
async function saveEdits() {
  if (!Object.keys(edits).length) { flash("Nothing changed yet."); return; }
  try {
    const r = await api(`/api/studio/projects/${current}/edit`, { method: "POST", body: JSON.stringify({ lines: edits }) });
    edits = {};
    flash(r.changed ? `Saved ${r.changed} change(s). The video is being remade.` : "Nothing changed.");
    refresh();
  } catch (e) { flash(e.message, true); }
}

function renderCheck(r) {
  const box = $("#t-check");
  const c = r.factcheck;
  if (!c) { box.replaceChildren(h("p", { class: "muted" }, "Not checked yet.")); return; }
  const word = { pass: "Passed: no problems found", fixed: "Problems found and fixed", fail: "Needs a rewrite: read carefully" }[c.verdict];
  box.replaceChildren(h("p", {}, h("span", { class: "verdict" }, word), " · " + c.summary),
    ...c.issues.map(i => h("div", { class: "issue " + i.severity },
      h("b", {}, `${i.scene} (${i.target} ${i.index + 1}): `), i.problem,
      h("div", { class: "small" }, h("s", {}, i.original)), h("div", { class: "small" }, "→ " + i.fixed),
      h("div", { class: "muted small" }, i.applied ? "Fixed automatically" : "Not applied: check this line yourself"))),
    c.issues.length ? null : h("p", { class: "muted" }, "Every line matched the research brief."));
}

function renderSources(r) {
  const b = r.brief;
  const box = $("#t-sources");
  if (!b) { box.replaceChildren(h("p", { class: "muted" }, "No research yet.")); return; }
  const link = (url, text) => url ? h("a", { href: url, target: "_blank", rel: "noopener" }, text || url) : text;
  box.replaceChildren(
    h("p", {}, b.summary), h("p", { class: "muted small" }, `Claude read ${r.pages_read || 0} web pages.`),
    h("table", { class: "facts-t" }, h("tr", {}, h("th", {}, "#"), h("th", {}, "Fact"), h("th", {}, "Source"), h("th", {}, "Confidence")),
      ...b.facts.map(f => h("tr", {}, h("td", {}, f.id), h("td", {}, f.fact),
        h("td", {}, link(f.source_url, f.source_title), f.source_opened ? null : h("div", { class: "error small" }, "page not opened: check it")),
        h("td", {}, f.confidence)))),
    b.myths.length ? h("div", {}, h("h3", {}, "Myths corrected"), h("ul", {}, b.myths.map(m => h("li", {}, h("s", {}, m.claim), " → " + m.correction)))) : null,
    b.open_questions.length ? h("div", {}, h("h3", {}, "Still debated"), h("ul", {}, b.open_questions.map(q => h("li", {}, q)))) : null,
    b.reading.length ? h("div", {}, h("h3", {}, "Books and further reading"), h("ul", {}, b.reading.map(x => h("li", {}, `${x.author}, ${x.title} (${x.year})`)))) : null);
}

function renderUpload(r) {
  const box = $("#t-upload");
  if (!r.plan) { box.replaceChildren(); return; }
  const p = r.plan;
  box.replaceChildren(h("h3", {}, "Titles"), h("ul", {}, p.titles.map(t => h("li", {}, t))),
    h("h3", {}, "Thumbnail"), h("p", {}, `${p.thumbnail.kicker} · ${p.thumbnail.headline.replace("|", " ")}`),
    h("h3", {}, "Description"), h("pre", {}, p.description),
    h("h3", {}, "Shorts"), h("ul", {}, p.shorts.map(s => h("li", {}, h("b", {}, s.hook.replace(/\*/g, "")), ` · ${s.caption} ${s.hashtags.join(" ")}`))),
    h("p", { class: "muted small" }, "The Publisher fills these in for you when you choose this video there."));
}

loadSetup().catch(e => flash(e.message, true));
loadProjects().catch(e => flash(e.message, true));
const want = new URLSearchParams(location.search).get("project");
if (want) open(want);
