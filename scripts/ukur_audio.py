#!/usr/bin/env python3
"""ukur_audio.py — mesin ukur audio-analyzer: loudness terintegrasi + true peak + peta jeda + tempo bicara.

Mengikuti references/protokol-ukur.md: loudness dari blok JSON `loudnorm` ffmpeg (input_i / input_tp / input_lra),
peta jeda dari `silencedetect=noise=-40dB:d=0.8`, tempo bicara dari transkrip bertimestamp (bila diberikan).
Hanya ffmpeg + pustaka standar. Keluaran deterministik: dua kali jalan pada berkas yang sama menghasilkan angka yang sama.

Pakai: python3 -I ukur_audio.py <media> [--transcript transcript.txt] [--out audio-metrics.txt]
Format transkrip yang dikenali: baris `[MM:SS] teks` atau `MM:SS teks` (satu segmen per baris, timestamp = awal segmen).
Tanpa --out, hasil dicetak ke stdout.
"""
import argparse, json, re, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("media"); ap.add_argument("--transcript", default=None); ap.add_argument("--out", default=None)
    a = ap.parse_args()
    lines = []

    # ---------- loudness (protokol-ukur §2) ----------
    loud = run(["ffmpeg", "-hide_banner", "-i", a.media, "-af", "loudnorm=print_format=json", "-f", "null", "-"])
    mj = re.search(r"\{\s*\"input_i\".*?\}", loud.stderr, re.S)
    if mj:
        j = json.loads(mj.group(0))
        lines.append(f"integrated_loudness_LUFS: {j['input_i']}")
        lines.append(f"true_peak_dBTP: {j['input_tp']}")
        lines.append(f"loudness_range_LU: {j['input_lra']}")
        lines.append("loudness_mode: loudnorm (ffmpeg, BS.1770)")
    else:
        lines.append("integrated_loudness_LUFS: TIDAK TERUKUR (blok loudnorm tidak terbaca)")

    # ---------- peta jeda (protokol-ukur §3: -40 dB, d=0,8) ----------
    sil = run(["ffmpeg", "-hide_banner", "-i", a.media, "-af", "silencedetect=noise=-40dB:d=0.8", "-f", "null", "-"])
    starts = re.findall(r"silence_start: ([0-9.]+)", sil.stderr)
    ends = re.findall(r"silence_end: ([0-9.]+)", sil.stderr)
    pauses = sorted(((float(x), float(y), float(y) - float(x)) for x, y in zip(starts, ends)), key=lambda p: -p[2])
    lines.append(f"pauses_ge_0.8s_at_-40dB: {len(pauses)}")
    lines.append(f"pauses_ge_1.5s: {sum(1 for p in pauses if p[2] >= 1.5)}")
    for x, y, d in pauses[:15]:
        lines.append(f"pause {x:.1f}s -> {y:.1f}s ({d:.1f}s)")

    # ---------- tempo bicara dari transkrip bertimestamp (protokol-ukur §4) ----------
    if a.transcript:
        segs = []
        for ln in open(a.transcript, encoding="utf-8", errors="ignore"):
            m = re.match(r"\[?(\d+):(\d{2})(?::(\d{2}))?\]?\s+(.*)", ln.strip())
            if m:
                if m.group(3) is not None:
                    t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
                else:
                    t = int(m.group(1)) * 60 + int(m.group(2))
                segs.append((t, m.group(4)))
        if segs:
            words = sum(len(t.split()) for _, t in segs)
            span_min = (segs[-1][0] - segs[0][0]) / 60.0
            lines.append(f"transcript_segments: {len(segs)}")
            lines.append(f"transcript_words: {words}")
            if span_min > 0:
                lines.append(f"speech_tempo_WPM: {words / span_min:.0f} (kata / rentang antar-segmen {span_min:.1f} mnt; perkiraan kasar — segmen terakhir tidak dihitung durasinya)")
        else:
            lines.append("speech_tempo_WPM: TIDAK TERUKUR (tidak ada baris transkrip bertimestamp yang terbaca)")

    out = "\n".join(lines) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(out)
        print(f"tertulis: {a.out}")
    sys.stdout.write(out)

if __name__ == "__main__":
    main()
