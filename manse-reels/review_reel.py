"""Build the Google Maps review ad reel (1080x1920, 30 fps, music + sound effects).

Usage: python3 review_reel.py   ->  reels/11-google-reviews.mp4 (+ cover jpg)
Review text is quoted from the shop's public Google Maps reviews; reviewers are shown
by first name and last initial only.
"""
import json
import subprocess
from pathlib import Path

import audio

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
WORK = HERE / "work" / "11-google-reviews"
OUT = HERE / "reels" / "11-google-reviews.mp4"
FPS = 30

REVIEWS = [
    {"name": "Ari K.", "sub": "Korean customer · translated from Korean", "img": "kimchi-jjigae", "dish": "Kimchi Jjigae",
     "q": "I'm Korean, and I tried the kimchi jjigae out of curiosity. It was <b>so amazing</b>. If you're craving kimchi jjigae, you have to give this a try!"},
    {"name": "Racha N.", "sub": "Local Guide", "img": "bulgogi", "dish": "Bulgogi",
     "q": "Had the Bulgogi!! <b>Absolutely divine.</b> Great service."},
    {"name": "Paige W.", "sub": "Google review", "img": "buldak-omelete", "dish": "Buldak Omelete",
     "q": "We had the Buldak omelette, it was <b>delicious, so moreish</b> and arrived very hot."},
    {"name": "Zin Wai N.", "sub": "Google review", "img": "bibimbap", "dish": "Bibimbap",
     "q": "The bibimbap portion was <b>generous, with plenty of meat.</b> Kimchi is super delicious."},
    {"name": "제이니", "sub": "Local Guide · translated from Korean", "img": "tteokbokki", "dish": "Tteokbokki & Kimbap",
     "q": "Gimbap, spicy chicken, and tteokbokki — <b>it really tastes like Korea.</b> I recommend it."},
    {"name": "Alastor V.", "sub": "Google review", "img": "gangjeong", "dish": "Gogi-gangjeong",
     "q": "<b>Great food for a great price</b> and the family that owns it is lovely."},
]

HOOK = 3.6
SCENE = 4.3
END = 5.6
TOTAL = HOOK + SCENE * len(REVIEWS) + END

STAR = ('<svg viewBox="0 0 24 24"><path d="M12 1.8l3.1 6.5 7.1.9-5.2 4.9 1.3 7.1L12 17.8 5.7 21.2 7 14.1 '
        '1.8 9.2l7.1-.9z"/></svg>')


def font(name, file):
    return f"@font-face{{font-family:'{name}';src:url('{(HERE / 'fonts' / file).as_uri()}');}}"


def img(n):
    return (HERE / "assets" / "menu" / f"{n}.jpg").as_uri()


def stars(start, cls="st"):
    return "".join(f'<i class="{cls}" style="animation-delay:{start + i * 0.09:.2f}s">{STAR}</i>' for i in range(5))


def scene_html(i, r, t0):
    t1 = t0 + SCENE
    return f"""
<section class="sc" style="animation:scIn .35s {t0:.2f}s both, scOut .3s {t1 - 0.3:.2f}s forwards">
  <div class="bg" style="background-image:url('{img(r['img'])}');animation:kb {SCENE + .4:.2f}s linear {t0:.2f}s both"></div>
  <div class="shade"></div>
  <div class="chip" style="animation:drop .5s cubic-bezier(.2,1.4,.4,1) {t0 + .15:.2f}s both">{r['dish']}</div>
  <div class="count">{i + 1}/{len(REVIEWS)}</div>
  <div class="card" style="animation:rise .55s cubic-bezier(.2,1.2,.35,1) {t0 + .25:.2f}s both">
    <div class="who">
      <div class="av">{r['name'][0]}</div>
      <div><div class="nm">{r['name']}</div><div class="sub">{r['sub']}</div></div>
      <div class="g">G</div>
    </div>
    <div class="stars">{stars(t0 + .6)}</div>
    <div class="q">&ldquo;{r['q']}&rdquo;</div>
  </div>
</section>"""


def build_html():
    t = HOOK
    scenes = []
    for i, r in enumerate(REVIEWS):
        scenes.append(scene_html(i, r, t))
        t += SCENE
    e0 = t
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{font('Lucky', 'LuckiestGuy.ttf')}{font('Prompt', 'Prompt-Bold.ttf')}{font('PromptM', 'Prompt-Medium.ttf')}
{font('PromptX', 'Prompt-ExtraBold.ttf')}{font('Han', 'BlackHanSans.ttf')}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#1a0a0a;font-family:'Prompt','Han',sans-serif;color:#fff}}
.sc,.hook,.end{{position:absolute;inset:0;overflow:hidden}}
.bg{{position:absolute;inset:-40px;background-size:cover;background-position:center}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.05) 28%,rgba(0,0,0,.15) 50%,rgba(20,0,0,.88) 100%)}}
.chip{{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:#e63226;padding:18px 44px;border-radius:60px;
  font-family:'Lucky';font-size:64px;letter-spacing:2px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.45)}}
.count{{position:absolute;top:60px;right:60px;font-family:'PromptX';font-size:38px;opacity:.85}}
.card{{position:absolute;left:60px;right:60px;bottom:230px;background:#fff;color:#1d1d1d;border-radius:44px;padding:52px 56px 60px;
  box-shadow:0 30px 80px rgba(0,0,0,.55)}}
.who{{display:flex;align-items:center;gap:26px}}
.av{{width:104px;height:104px;border-radius:50%;background:#e63226;color:#fff;display:flex;align-items:center;justify-content:center;
  font-family:'PromptX','Han';font-size:54px;flex:none}}
.nm{{font-family:'PromptX','Han';font-size:50px;line-height:1.1}}
.sub{{font-family:'PromptM';font-size:30px;color:#777;margin-top:4px}}
.g{{margin-left:auto;width:76px;height:76px;border-radius:50%;border:5px solid #4285f4;color:#4285f4;font-family:'PromptX';
  font-size:46px;display:flex;align-items:center;justify-content:center;flex:none}}
.stars{{display:flex;gap:10px;margin:34px 0 26px}}
.st{{width:66px;height:66px;display:block;animation:pop .35s cubic-bezier(.2,1.8,.4,1) both}}
.st svg,.hs svg{{width:100%;height:100%;fill:#fbbc04}}
.q{{font-family:'PromptM','Han';font-size:54px;line-height:1.32}}
.q b{{font-family:'PromptX','Han';color:#e63226;font-weight:normal}}
/* hook */
.hook{{background:radial-gradient(circle at 50% 38%,#8e1c14 0%,#3a0b08 60%,#160404 100%);animation:scOut .3s {HOOK - .3:.2f}s forwards}}
.hook .mas{{position:absolute;width:520px;left:280px;top:1180px;border-radius:50%;animation:rise .6s cubic-bezier(.2,1.3,.4,1) .9s both}}
.gm{{position:absolute;top:250px;width:100%;text-align:center;font-family:'PromptX';font-size:58px;letter-spacing:3px;opacity:.9;
  animation:drop .5s .1s both}}
.big{{position:absolute;top:370px;width:100%;text-align:center;font-family:'Lucky';font-size:330px;line-height:1;color:#fbbc04;
  text-shadow:0 14px 0 #7a1209;animation:zoom .6s cubic-bezier(.2,1.6,.4,1) .3s both}}
.hstars{{position:absolute;top:740px;width:100%;display:flex;justify-content:center;gap:18px}}
.hs{{width:120px;height:120px;display:block;animation:pop .35s cubic-bezier(.2,1.8,.4,1) both}}
.rv{{position:absolute;top:880px;width:100%;text-align:center;font-family:'PromptX';font-size:62px;animation:rise .5s 1.1s both}}
.rv2{{position:absolute;top:980px;width:100%;text-align:center;font-family:'Lucky';font-size:84px;color:#fff;animation:rise .5s 1.5s both}}
/* end */
.end{{background:radial-gradient(circle at 50% 35%,#8e1c14 0%,#3a0b08 65%,#160404 100%);animation:scIn .4s {e0:.2f}s both}}
.end .logo{{position:absolute;left:50%;top:170px;width:470px;transform:translateX(-50%);border-radius:36px;
  box-shadow:0 20px 60px rgba(0,0,0,.5);animation:zoomc .6s cubic-bezier(.2,1.5,.4,1) {e0 + .2:.2f}s both}}
.e1{{position:absolute;top:1010px;width:100%;text-align:center;font-family:'Lucky';font-size:92px;line-height:1.05;color:#fbbc04;
  animation:rise .5s {e0 + .6:.2f}s both}}
.e2{{position:absolute;top:1230px;width:100%;text-align:center;font-family:'PromptX';font-size:56px;animation:rise .5s {e0 + .9:.2f}s both}}
.e3{{position:absolute;top:1315px;width:100%;text-align:center;font-family:'PromptM';font-size:42px;opacity:.9;animation:rise .5s {e0 + 1.1:.2f}s both}}
.e4{{position:absolute;top:1450px;left:50%;transform:translateX(-50%);background:#fff;color:#e63226;padding:22px 54px;border-radius:70px;
  font-family:'PromptX';font-size:50px;white-space:nowrap;animation:pulse 1s ease-in-out {e0 + 1.6:.2f}s 4 both}}
.e5{{position:absolute;top:1620px;width:100%;text-align:center;font-family:'PromptX';font-size:46px;color:#fbbc04;animation:rise .5s {e0 + 1.4:.2f}s both}}
@keyframes scIn{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes scOut{{from{{opacity:1}}to{{opacity:0}}}}
@keyframes kb{{from{{transform:scale(1.02)}}to{{transform:scale(1.16)}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(90px)}}to{{opacity:1;transform:none}}}}
@keyframes drop{{from{{opacity:0;transform:translate(-50%,-60px)}}to{{opacity:1;transform:translate(-50%,0)}}}}
@keyframes pop{{from{{opacity:0;transform:scale(0)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes zoom{{from{{opacity:0;transform:scale(.3)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes zoomc{{from{{opacity:0;transform:translateX(-50%) scale(.4)}}to{{opacity:1;transform:translateX(-50%) scale(1)}}}}
@keyframes pulse{{0%,100%{{transform:translateX(-50%) scale(1)}}50%{{transform:translateX(-50%) scale(1.07)}}}}
.gm{{transform:none}}
</style></head><body>
<div class="hook">
  <div class="gm" style="animation-name:scIn">RATED ON GOOGLE MAPS</div>
  <div class="big">4.9</div>
  <div class="hstars">{stars(.75, 'hs')}</div>
  <div class="rv">from 55 happy customers</div>
  <div class="rv2">SEE WHAT THEY SAY!</div>
  <img class="mas" src="{img('mascot')}">
</div>
{''.join(scenes)}
<div class="end">
  <img class="logo" src="{img('logo')}">
  <div class="e1">COME TASTE<br>IT YOURSELF!</div>
  <div class="e2">Lanna Square · Chiang Mai</div>
  <div class="e3">behind Zoe In Yellow · opens 6 PM</div>
  <div class="e4">Real Korean taste · friendly prices</div>
  <div class="e5">FB: MANSE-Korean Food</div>
</div>
</body></html>"""


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "reel.html").write_text(build_html(), encoding="utf-8")
    sfx = [(0.3, "boom", 0.6)] + [(0.75 + i * 0.09, "pop", 0.35) for i in range(5)] + [(1.5, "ding", 0.5)]
    t = HOOK
    for _ in REVIEWS:
        sfx += [(t - 0.05, "whoosh", 0.5)] + [(t + 0.6 + i * 0.09, "pop", 0.22) for i in range(5)]
        t += SCENE
    sfx += [(t, "whoosh", 0.5), (t + 0.2, "boom", 0.5), (t + 0.6, "ding", 0.5)]
    audio.make_music(TOTAL, WORK / "music.wav", shift=2, seed=11)
    audio.make_sfx_track(sfx, TOTAL, WORK / "sfx.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(WORK / "music.wav"), "-i", str(WORK / "sfx.wav"),
                    "-filter_complex", "[0][1]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9",
                    "-ar", "48000", "-t", f"{TOTAL:.3f}", str(WORK / "mix.wav")], check=True)
    jobs = [{"html": str(WORK / "reel.html"), "mp4": str(WORK / "video.mp4"), "w": 1080, "h": 1920, "dur": TOTAL, "fps": FPS}]
    (WORK / "jobs.json").write_text(json.dumps(jobs))
    subprocess.run(["node", str(REPO / "pipeline" / "render.js"), str(WORK / "jobs.json")], check=True)
    OUT.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(WORK / "video.mp4"), "-i", str(WORK / "mix.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.4", "-i", str(WORK / "video.mp4"), "-frames:v", "1",
                    "-q:v", "2", str(OUT.with_name(OUT.stem + "-cover.jpg"))], check=True)
    print("\n", OUT, f"{TOTAL:.1f}s")


if __name__ == "__main__":
    main()
