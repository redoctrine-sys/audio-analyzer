#!/usr/bin/env python3
"""ukur_nada.py — mesin ukur nada audio-analyzer: pitch (F0) + tempo ketukan dari librosa (ISC).

Mengikuti references/protokol-ukur.md §6: pitch dari `librosa.pyin` (median + rentang persentil
10–90 dari frame bersuara), tempo dari `librosa.beat.beat_track` (BPM + jumlah beat).
Masukan boleh berkas audio atau video (trek audio diekstrak dulu dengan ffmpeg ke WAV sementara).
Status angka: TERUKUR oleh alat tetapi berlabel [T] — belum dibandingkan dengan referensi
manusia; jangan mengutipnya sebagai vonis putus sebelum validasi itu (lihat SKILL.md Tahap 2).

Pakai: python3 -I ukur_nada.py <media> [--out nada-metrics.txt] [--sr 22050]
Butuh: librosa (pip install librosa) + ffmpeg/ffprobe di PATH untuk masukan video.
Skrip memeriksa prasyarat di AWAL dan berhenti dengan pesan jelas bila ada yang kurang.
Tanpa --out, hasil hanya dicetak ke stdout.
"""
import argparse, os, shutil, subprocess, sys, tempfile

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("media")
    ap.add_argument("--out", default=None, help="berkas keluaran (default: hanya stdout)")
    ap.add_argument("--sr", type=int, default=22050, help="sample rate muat audio (default: 22050)")
    a = ap.parse_args()
    media = os.path.abspath(a.media)
    if not os.path.exists(media):
        print("GAGAL: berkas media tidak ditemukan:", media, file=sys.stderr); sys.exit(2)
    # ---------- prasyarat (gagal awal, sebelum kerja apa pun) ----------
    try:
        import librosa
        import numpy as np
    except ImportError as e:
        print("GAGAL: butuh librosa (pip install librosa):", e, file=sys.stderr); sys.exit(2)
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"GAGAL: {tool} tidak ditemukan di PATH — pasang ffmpeg dulu.", file=sys.stderr); sys.exit(2)

    # ---------- siapkan audio kerja (video → ekstrak WAV mono sementara) ----------
    tmpdir = tempfile.mkdtemp(prefix="ukur_nada_", dir=os.path.expanduser("~/workspace/tmp"))
    src = media
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
                            "-of", "csv=p=0", media], capture_output=True, text=True).stdout
    if "video" in probe:
        src = os.path.join(tmpdir, "audio-kerja.wav")
        r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", media,
                            "-vn", "-ac", "1", "-ar", str(a.sr), "-c:a", "pcm_s16le", src],
                           capture_output=True, text=True)
        if r.returncode or not os.path.exists(src):
            print("GAGAL: ekstrak audio dari video gagal:", r.stderr[-300:], file=sys.stderr); sys.exit(1)

    y, sr = librosa.load(src, sr=a.sr, mono=True)
    dur = len(y) / sr
    lines = [f"file: {os.path.basename(media)}",
             f"duration_s: {dur:.2f}",
             f"sample_rate: {sr}",
             f"librosa: {librosa.__version__}",
             "status: [T] terukur alat — belum dibandingkan referensi manusia"]

    # ---------- pitch (protokol-ukur §6: pyin, median + persentil 10–90 dari frame bersuara) ----------
    f0, voiced, _prob = librosa.pyin(y, fmin=librosa.note_to_hz("C2"),
                                     fmax=librosa.note_to_hz("C7"), sr=sr)
    f0v = f0[voiced] if f0 is not None else np.array([])
    f0v = f0v[~np.isnan(f0v)]
    if len(f0v):
        lines.append(f"pitch_median_Hz: {np.median(f0v):.1f}")
        lines.append(f"pitch_p10_Hz: {np.percentile(f0v, 10):.1f}")
        lines.append(f"pitch_p90_Hz: {np.percentile(f0v, 90):.1f}")
        lines.append(f"voiced_ratio: {len(f0v) / max(len(f0), 1):.2f}")
    else:
        lines.append("pitch_median_Hz: TIDAK TERUKUR (tidak ada frame bersuara terbaca pyin)")

    # ---------- tempo ketukan (beat_track) ----------
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    bpm = float(np.asarray(tempo).flat[0])
    lines.append(f"tempo_BPM: {bpm:.1f}")
    lines.append(f"beat_count: {len(beats)}")

    out = "\n".join(lines) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"tertulis: {a.out}")
    sys.stdout.write(out)
    shutil.rmtree(tmpdir, ignore_errors=True)

if __name__ == "__main__":
    main()
