"""Original background music, generated from scratch (no copyright issues).

A calm ambient bed: soft pad chords plus a gentle piano-like arpeggio, with echo for space.
It is mixed under the narration and automatically ducks (gets quieter) while the voice speaks.
"""
import subprocess

import numpy as np

SR = 32000
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def hz(name):
    n, octave = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((NOTE[n] + 12 * (octave + 1) - 69) / 12)


# A calm minor progression (Am - Fmaj7 - C - G), each chord 8 seconds
PROGRESSION = [
    ["A2", "E3", "A3", "C4", "E4"],
    ["F2", "C3", "A3", "E4", "A4"],
    ["C3", "G3", "C4", "E4", "G4"],
    ["G2", "D3", "G3", "B3", "D4"],
]
CHORD_SEC = 8.0


def _pad(freqs, dur):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for f in freqs:
        for det in (-0.0018, 0.0, 0.0021):  # three slightly detuned voices = warm chorus
            out += np.sin(2 * np.pi * f * (1 + det) * t + np.random.uniform(0, 6.28))
            out += 0.25 * np.sin(2 * np.pi * 2 * f * (1 + det) * t)
    env = np.minimum(1, t / 2.5) * np.minimum(1, (dur - t) / 2.5)  # slow swell in and out
    return out * env / (len(freqs) * 4)


def _pluck(f, dur=3.0):
    t = np.arange(int(dur * SR)) / SR
    tone = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    return tone * np.exp(-t * 2.2) * np.minimum(1, t / 0.01)


def compose(seconds, seed=11):
    rng = np.random.default_rng(seed)
    np.random.seed(seed)
    n = int((seconds + 4) * SR)
    mix = np.zeros(n + int(12 * SR))
    step = int(CHORD_SEC * SR)
    overlap = int(2.5 * SR)
    i = 0
    while i * step < n:
        chord = PROGRESSION[i % len(PROGRESSION)]
        freqs = [hz(c) for c in chord]
        pad = _pad(freqs, CHORD_SEC + 2.5)
        s = i * step
        mix[s:s + len(pad)] += pad * 0.55
        # gentle arpeggio: 8 notes per chord, upper chord tones, slightly random velocity
        for k in range(8):
            f = hz(chord[1 + (k % 4)]) * 2
            pl = _pluck(f) * rng.uniform(.10, .18)
            p0 = s + int(k * CHORD_SEC / 8 * SR)
            mix[p0:p0 + len(pl)] += pl[: len(mix) - p0]
        i += 1
    mix = mix[:n]
    mix /= np.max(np.abs(mix)) + 1e-9
    return mix * 0.8, overlap


def make_bed(seconds, out_wav, level_lufs=-30):
    """Write a stereo 48 kHz music bed of the given length, with echo and loudness normalised."""
    mono, _ = compose(seconds)
    raw = str(out_wav) + ".raw.f32"
    mono.astype(np.float32).tofile(raw)
    af = (f"aecho=0.8:0.6:90|230|470:0.28|0.18|0.12,lowpass=f=5200,highpass=f=60,"
          f"afade=t=in:d=3,afade=t=out:st={max(0, seconds - 4):.2f}:d=4,loudnorm=I={level_lufs}:TP=-3:LRA=7")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", raw,
                    "-af", af, "-ar", "48000", "-ac", "2", "-t", f"{seconds:.3f}", str(out_wav)], check=True)
    import os
    os.remove(raw)


def mix_under(voice_wav, music_wav, out_wav):
    """Voice on top; music ducks automatically while the voice is speaking."""
    fc = ("[1:a]anull[m];[0:a]asplit=2[v][sc];"
          "[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=120:release=900[duck];"
          "[v][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(voice_wav), "-i", str(music_wav),
                    "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", str(out_wav)], check=True)


# ---------------------------------------------------------------- "sorrow": solo piano + violin (+ cello), D minor, slow
SORROW_BPM = 63
SORROW_CHORDS = [  # (piano voicing, cello root)
    (["D2", "A2", "D3", "F3", "A3"], "D3"), (["A#1", "F2", "A#2", "D3", "F3"], "A#2"),
    (["F2", "C3", "F3", "A3", "C4"], "F2"), (["C2", "G2", "C3", "E3", "G3"], "C3"),
    (["D2", "A2", "D3", "F3", "A3"], "D3"), (["G1", "D2", "G2", "A#2", "D3"], "G2"),
    (["A#1", "F2", "A#2", "D3", "F3"], "A#2"), (["A1", "E2", "A2", "C#3", "E3"], "A2"),
]
# violin melody per chord: (note, beats); 8 beats per chord
SORROW_MELODY = [
    [("A4", 4), ("F4", 2), ("G4", 2)], [("F4", 6), ("D4", 2)],
    [("A4", 4), ("C5", 2), ("A#4", 2)], [("G4", 6), ("E4", 2)],
    [("F4", 3), ("E4", 1), ("D4", 4)], [("A#4", 4), ("A4", 2), ("G4", 2)],
    [("F4", 4), ("D5", 4)], [("C#5", 4), ("E4", 2), ("A4", 2)],
]


def _piano(f, dur, vel=0.5):
    """Additive piano: inharmonic partials, two detuned strings, brighter when struck harder."""
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    B = 0.00035
    for n in range(1, 11):
        fn = n * f * np.sqrt(1 + B * n * n)
        if fn > SR / 2.2:
            break
        amp = (1 / n ** (1.6 - vel * 0.6))
        dec = np.exp(-t * (0.55 + 0.35 * n)) * 0.7 + 0.3 * np.exp(-t * (0.25 + 0.12 * n))
        for det in (-0.00035, 0.00035):
            out += amp * dec * np.sin(2 * np.pi * fn * (1 + det) * t + n)
    out *= np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.15)
    return out * vel / 4


def _bowed(f, dur, bright=1.0, rng=None):
    """Additive bowed string: slow bow attack, delayed vibrato, body resonances, a little bow noise."""
    rng = rng or np.random.default_rng(1)
    t = np.arange(int(dur * SR)) / SR
    vib_depth = 0.0045 * np.clip((t - 0.35) / 0.6, 0, 1)
    vib = vib_depth * np.sin(2 * np.pi * 5.3 * t + rng.uniform(0, 6))
    drift = 0.0008 * np.sin(2 * np.pi * 0.31 * t + rng.uniform(0, 6))
    phase = 2 * np.pi * f * np.cumsum(1 + vib + drift) / SR
    out = np.zeros_like(t)
    for n in range(1, 16):
        fn = n * f
        if fn > 9000:
            break
        body = 1 + 1.6 * np.exp(-((fn - 450) / 220) ** 2) + 1.2 * np.exp(-((fn - 2600) / 700) ** 2)  # wood + bridge
        out += (body / n ** (1.25 / bright)) * np.sin(n * phase)
    bow = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.6  # swell over the note
    env = np.minimum(1, t / 0.28) * np.minimum(1, (dur - t) / 0.35) * (0.75 + 0.25 * bow)
    noise = rng.normal(0, 1, len(t))
    noise = np.convolve(noise, np.ones(24) / 24, mode="same") * 0.004
    return (out / 6 + noise) * env


def compose_sorrow(seconds, seed=5):
    """Original slow piece in D minor: piano arpeggios, a violin melody, cello roots. Returns stereo float array."""
    rng = np.random.default_rng(seed)
    beat = 60 / SORROW_BPM
    chord_len = 8 * beat
    n = int((seconds + 6) * SR)
    L = np.zeros(n + int(12 * SR))
    R = np.zeros_like(L)

    def put(buf, x, start, g):
        s = int(start * SR)
        if s >= len(buf):
            return
        e = min(len(buf), s + len(x))
        buf[s:e] += x[:e - s] * g

    order = [0, 1, 2, 3, 4, 3, 2]  # arpeggio up and down (indexes into the voicing)
    k = 0
    while k * chord_len < seconds + 4:
        cyc = ((k + 4) // 8) % 4    # 0 piano only, 1 + violin, 2 + violin high + cello, 3 piano only (breathe)
        voicing, root = SORROW_CHORDS[k % 8]
        t0 = k * chord_len
        for j in range(16):        # eighth notes
            note = voicing[order[j % len(order)] if j < 14 else 0]
            v = rng.uniform(.30, .42) * (1.15 if j in (0, 8) else 1) * (0.85 if cyc == 3 else 1)
            p = _piano(hz(note), 3.2, v)
            put(L, p, t0 + j * beat / 2, 0.62)
            put(R, p, t0 + j * beat / 2, 0.48)
        if cyc in (0, 3):    # sparse high piano notes when the violin rests
            for b, (m, _) in zip((0, 4), SORROW_MELODY[k % 8][:2]):
                p = _piano(hz(m) * 2, 3.5, .28)
                put(L, p, t0 + b * beat, .5)
                put(R, p, t0 + b * beat, .55)
        if cyc in (1, 2):
            pos = 0
            for m, beats in SORROW_MELODY[k % 8]:
                f = hz(m) * (2 if cyc == 2 else 1)
                d = beats * beat + 0.25
                vl = _bowed(f, d, 1.0, rng)
                put(L, vl, t0 + pos * beat, 0.34)
                put(R, vl, t0 + pos * beat, 0.46)
                pos += beats
        if cyc == 2:
            c = _bowed(hz(root) / 2, chord_len + 0.3, 0.8, rng)
            put(L, c, t0, 0.30)
            put(R, c, t0, 0.24)
        k += 1
    L, R = L[:n], R[:n]
    peak = max(np.max(np.abs(L)), np.max(np.abs(R))) + 1e-9
    return np.stack([L, R], axis=1) / peak * 0.8


def _impulse(sec=3.2, seed=3):
    """Synthetic concert-hall impulse response (stereo, decaying noise)."""
    rng = np.random.default_rng(seed)
    t = np.arange(int(sec * SR)) / SR
    ir = rng.normal(0, 1, (len(t), 2)) * np.exp(-t * 6.9 / sec)[:, None]
    ir[:int(0.012 * SR)] = 0
    ir[0] = 1.0
    return ir * 0.12


def make_sorrow_bed(seconds, out_wav, level_lufs=-26):
    import os
    import soundfile as sf
    st = compose_sorrow(seconds)
    raw, irf = str(out_wav) + ".raw.wav", str(out_wav) + ".ir.wav"
    sf.write(raw, st.astype(np.float32), SR)
    sf.write(irf, _impulse().astype(np.float32), SR)
    fc = (f"[0:a][1:a]afir=dry=10:wet=7[r];[r]highpass=f=45,lowpass=f=9000,"
          f"afade=t=in:d=3,afade=t=out:st={max(0, seconds - 5):.2f}:d=5,loudnorm=I={level_lufs}:TP=-3:LRA=9[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", irf, "-filter_complex", fc, "-map", "[o]",
                    "-ar", "48000", "-ac", "2", "-t", f"{seconds:.3f}", str(out_wav)], check=True)
    os.remove(raw)
    os.remove(irf)


# ---------------------------------------------------------------- "pulse": light documentary groove, D minor, 92 BPM
# Soft kick, shaker, plucked ostinato, round bass and a pad. Curious and moving forward, never cheerful.
PULSE_BPM = 92
PULSE_CHORDS = [  # (root for bass, ostinato notes)
    ("D2", ["D4", "F4", "A4", "C5"]), ("A#1", ["D4", "F4", "A#4", "A4"]),
    ("F2", ["C4", "F4", "A4", "G4"]), ("C2", ["C4", "E4", "G4", "D5"]),
]


def _kick(dur=0.32):
    t = np.arange(int(dur * SR)) / SR
    f = 46 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)


def _shaker(rng, dur=0.07):
    t = np.arange(int(dur * SR)) / SR
    x = rng.normal(0, 1, len(t))
    x = np.diff(x, prepend=0)  # crude high-pass
    return x * np.exp(-t * 60) * 0.5


def _bass(f, dur):
    t = np.arange(int(dur * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 for k in range(1, 6))
    return x * np.minimum(1, t / 0.01) * np.exp(-t * 1.4) * np.minimum(1, (dur - t) / 0.05)


def compose_pulse(seconds, seed=9):
    rng = np.random.default_rng(seed)
    np.random.seed(seed)
    beat = 60 / PULSE_BPM
    bar = 4 * beat
    n = int((seconds + 6) * SR)
    L = np.zeros(n + int(12 * SR))
    R = np.zeros_like(L)

    def put(x, start, gl, gr):
        s = int(start * SR)
        if s >= len(L):
            return
        e = min(len(L), s + len(x))
        L[s:e] += x[:e - s] * gl
        R[s:e] += x[:e - s] * gr

    kick = _kick()
    k = 0
    while k * bar < seconds + 4:
        root, notes = PULSE_CHORDS[k % 4]
        t0 = k * bar
        sec = k % 16
        breakdown = sec in (14, 15)
        put(_pad([hz(x) for x in notes[:3]], bar + 2.5) * 0.9, t0, .5, .5)
        if not breakdown:
            b = _bass(hz(root), 2 * beat)
            put(b, t0, .55, .55)
            put(b, t0 + 2 * beat, .45, .45)
        for j in range(16 if not breakdown else 8):  # sixteenth-note pluck ostinato, ping-pong
            f = hz(notes[(j * 3) % 4]) * (2 if j % 8 == 6 else 1)
            v = rng.uniform(.09, .14) * (1.3 if j % 4 == 0 else 1)
            p = _pluck(f, 1.2) * v
            put(p, t0 + j * beat / 4 * (2 if breakdown else 1), .75 if j % 2 else .35, .35 if j % 2 else .75)
        if k >= 2 and not breakdown:
            for bt in range(4):
                put(kick, t0 + bt * beat, .42 if bt % 2 == 0 else .26, .42 if bt % 2 == 0 else .26)
                put(_shaker(rng), t0 + bt * beat + beat / 2, .07, .1)
                put(_shaker(rng), t0 + bt * beat + beat * .75, .035, .05)
        k += 1
    L, R = L[:n], R[:n]
    peak = max(np.max(np.abs(L)), np.max(np.abs(R))) + 1e-9
    return np.stack([L, R], axis=1) / peak * 0.8


def make_pulse_bed(seconds, out_wav, level_lufs=-27):
    import os
    import soundfile as sf
    st = compose_pulse(seconds)
    raw, irf = str(out_wav) + ".raw.wav", str(out_wav) + ".ir.wav"
    sf.write(raw, st.astype(np.float32), SR)
    sf.write(irf, _impulse(1.6).astype(np.float32), SR)
    fc = (f"[0:a][1:a]afir=dry=10:wet=3[r];[r]highpass=f=35,lowpass=f=10000,"
          f"afade=t=in:d=2,afade=t=out:st={max(0, seconds - 4):.2f}:d=4,loudnorm=I={level_lufs}:TP=-3:LRA=7[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", irf, "-filter_complex", fc, "-map", "[o]",
                    "-ar", "48000", "-ac", "2", "-t", f"{seconds:.3f}", str(out_wav)], check=True)
    os.remove(raw)
    os.remove(irf)


# ---------------------------------------------------------------- "orchestral": mystery bed for episode 17 (VISUALS §3, G11)
# Low strings (cello and bass drone in D minor), a slow five-note harp motif (D-F-A-G-E), a soft string pad, timpani
# swells on chapter starts and a far bell on cue. No percussion loop. Synthesised from scratch (no samples).
ORCH_CHORDS = [  # (bass root, pad voicing); 4 bars of about 9.5 s each, then repeat
    ("D2", ["D3", "A3", "F4"]), ("A#1", ["D3", "F3", "A#3"]), ("G1", ["D3", "G3", "A#3"]), ("A1", ["C#3", "E3", "A3"]),
    ("D2", ["D3", "F3", "A3"]), ("F1", ["C3", "F3", "A3"]), ("G1", ["D3", "G3", "A#3"]), ("A1", ["E3", "A3", "C#4"]),
]
ORCH_MOTIF = ["D4", "F4", "A4", "G4", "E4"]


def _harp(f, dur=4.0, vel=0.5):
    """Plucked harp string: bright attack, warm partials, long decay."""
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for n, a in ((1, 1.0), (2, .42), (3, .18), (4, .08), (5, .04)):
        out += a * np.exp(-t * (0.9 + 0.55 * n)) * np.sin(2 * np.pi * f * n * t + n * .7)
    return out * np.minimum(1, t / 0.006) * vel


def _timpani(dur=3.4, f=hz("D2")):
    """A soft timpani roll swelling up and dying away (pitched noise bursts on D)."""
    t = np.arange(int(dur * SR)) / SR
    rng = np.random.default_rng(7)
    out = np.zeros_like(t)
    for k in range(int(dur * 11)):   # roll: about 11 strokes a second
        s = int(k / 11 * SR)
        st = np.arange(int(0.6 * SR)) / SR
        hit = (np.sin(2 * np.pi * f * st) + .5 * np.sin(2 * np.pi * f * 1.5 * st) + .25 * rng.normal(0, 1, len(st)) * np.exp(-st * 40))
        hit *= np.exp(-st * 6) * rng.uniform(.6, 1)
        e = min(len(out), s + len(hit))
        out[s:e] += hit[:e - s]
    swell = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return out * swell * 0.22


def _bell(dur=6.0, f=hz("A4")):
    """A far, soft temple-like bell: inharmonic partials with long decays."""
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for r, a, d in ((0.5, .5, .5), (1.0, 1.0, .7), (2.0, .55, 1.0), (2.76, .35, 1.4), (5.4, .18, 2.2), (8.93, .08, 3.0)):
        out += a * np.exp(-t * d) * np.sin(2 * np.pi * f * r * t)
    return out * np.minimum(1, t / 0.003) * 0.32


def compose_orchestral(seconds, swells=(), bells=(), seed=17):
    """Stereo float array. swells: times (s) of chapter starts (a timpani swell rising into them); bells: times (s)."""
    rng = np.random.default_rng(seed)
    bar = 9.6
    n = int((seconds + 6) * SR)
    L = np.zeros(n + int(14 * SR))
    R = np.zeros_like(L)

    def put(x, start, gl, gr):
        s = int(max(0.0, start) * SR)
        if s >= len(L):
            return
        e = min(len(L), s + len(x))
        L[s:e] += x[:e - s] * gl
        R[s:e] += x[:e - s] * gr

    k = 0
    while k * bar < seconds + 4:
        root, voicing = ORCH_CHORDS[k % len(ORCH_CHORDS)]
        t0 = k * bar
        # cello + double bass drone on the root (two bows overlapping so the drone never breaks)
        put(_bowed(hz(root), bar + 1.6, 0.7, rng), t0 - 0.4, .34, .30)
        put(_bowed(hz(root) * 2, bar + 1.6, 0.8, rng), t0 - 0.2, .18, .22)
        # string pad (violas, second violins): soft, slow swell
        for j, nt in enumerate(voicing):
            put(_bowed(hz(nt), bar + 1.2, 0.9, rng), t0 + 0.3 * j, .07 + .02 * (j % 2), .09 - .02 * (j % 2))
        # harp: the five-note motif every other bar, otherwise two quiet chord tones
        if k % 2 == 0:
            for j, nt in enumerate(ORCH_MOTIF):
                put(_harp(hz(nt), 4.5, rng.uniform(.30, .38)), t0 + 1.2 + j * 1.15, .42, .30)
        else:
            for j, nt in enumerate(voicing[1:]):
                put(_harp(hz(nt) * 2, 4.0, .18), t0 + 2.0 + j * 2.4, .30, .40)
        k += 1
    for s in swells:   # rise into the chapter start
        put(_timpani(), s - 2.6, .5, .5)
    for s in bells:
        put(_bell(), s, .42, .48)
    L, R = L[:n], R[:n]
    peak = max(np.max(np.abs(L)), np.max(np.abs(R))) + 1e-9
    return np.stack([L, R], axis=1) / peak * 0.8


def make_orchestral_bed(seconds, out_wav, level_lufs=-30, swells=(), bells=()):
    import os
    import soundfile as sf
    st = compose_orchestral(seconds, swells, bells)
    raw, irf = str(out_wav) + ".raw.wav", str(out_wav) + ".ir.wav"
    sf.write(raw, st.astype(np.float32), SR)
    sf.write(irf, _impulse(3.6).astype(np.float32), SR)
    fc = (f"[0:a][1:a]afir=dry=10:wet=8[r];[r]highpass=f=38,lowpass=f=8500,"
          f"afade=t=in:d=3,afade=t=out:st={max(0, seconds - 5):.2f}:d=5,loudnorm=I={level_lufs}:TP=-3:LRA=9[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", irf, "-filter_complex", fc, "-map", "[o]",
                    "-ar", "48000", "-ac", "2", "-t", f"{seconds:.3f}", str(out_wav)], check=True)
    os.remove(raw)
    os.remove(irf)
