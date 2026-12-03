# audio-analyzer

A standalone skill for dissecting the SOUND of a reference video or audio
file into a single layered analysis report covering all three audio layers
at once — voice-over (VO), background music (BGM), and sound effects (SFX) —
plus the mix relations between them and a per-layer recreation recipe. It
is the companion of `script-analyzer` (which dissects the text of the same
video) and the in-depth version of `video-analyzer`'s short voice/audio
layer.

Precision rules mirror `video-analyzer`: numbers and timestamps come only
from tool output (ffmpeg loudness/silence measurement, timestamped
transcripts); claims carry evidence labels (`[TERBUKTI-AUDIO]` /
`[TERBUKTI-TRANSKRIP]` / `[INFERENSI]` / `[TIDAK TERUKUR]`); music and SFX
identification from a final mix is never stated as fact without supporting
evidence. The skill is written in Bahasa Indonesia. It analyzes reference
audio only — it does not cast or generate voices, choose production music,
or QC one's own productions.

## Contents

- `SKILL.md` — the skill (≈200 lines): layer-separation honesty rules, the
  4-stage pipeline (ingest & extract → base mix measurement → timestamped
  transcript and VO measurement → BGM/SFX inventory → report), and the
  8-layer report format: evidence basis & limits, measured mix numbers,
  VO layer (WPM overall and per segment, pause map vs beats, narrator
  profile, speaker consistency, dominant/leaking emotion), BGM layer
  (timestamped music segments, measured character, labelled mood,
  placement patterns), SFX layer (timestamped sound-event inventory by
  type and function), mix relations (VO–bed balance, ducking evidence,
  cross-layer silence), per-layer recreation recipes, and gaps.
- `references/protokol-ukur.md` — the measurement protocol: loudness
  (LUFS-I / true peak / LRA), silence and pause statistics, per-segment
  WPM, VO–bed level differences from clean windows, ducking evidence, the
  sound-diagnosis decision tree (hum, rumble, hiss, dynamic noise), named
  loudness standards with a 6-level verdict scale, and conditional pitch
  measurement.
- `references/kosakata-profil.md` — the reporting vocabulary: the
  five-axis voice profile, the dominant + leaking emotion format, measured
  vs inferred music character, and the SFX taxonomy (6 event types × 4
  cue functions) with clip metadata discipline for recreation recipes.

## Version history

- **1.3.0** (2026-12-03) — hearing-honesty round, from an Opus-led fix round against a combined three-lens critique: new Principle 7, "the agent does not hear" — every hearing claim must name its source: (a) a measuring tool, (b) Gemini labelled `[INFERENSI (Gemini)]`, or (c) a named human ear. `[TERBUKTI-AUDIO]` now means tool-measured only; the protocol's former "listening remains valid" wording is replaced; spectrum, SNR, and ducking claims carry [T] marks; loudness numbers defer to the canonical cross-skill standard instead of restating values.
- **1.2.0** (2026-12-02) — pitch & beat tempo are now measured: new `scripts/ukur_nada.py` (librosa, ISC — `pyin` pitch median + 10–90 percentile range, `beat_track` BPM) closes the former `[TIDAK TERUKUR]` pitch/tempo gap; its numbers carry a `[T]` label (tool-measured, not yet validated) until compared against a human reference. Script references renamed to the canonical `script-forge`.
- **1.1.0** (2026-12-02) — the skill ships its measurement engine: `scripts/ukur_audio.py` (integrated loudness + true peak from ffmpeg `loudnorm`, pause map from `silencedetect`, speech tempo from a timestamped transcript — exactly the measurements of `references/protokol-ukur.md`). First recorded run: the Fern reference video "How a Pilot Hijacked a Plane" → −14.18 LUFS-I, TP 0.25 dBTP, 3 pauses ≥1.5 s, 134 WPM over a 1,592-word transcript; two consecutive runs produce identical outputs. SKILL.md also states plainly that the recipe consumers (casting-suara, pencipta-bgm-sfx) are not yet published, so recipes currently end as reports.
- **1.0.1** (2026-12-02) — release hygiene: the internal "F6" code replaced
  by its actual name (mixed-emotion framework, dominant + leaking, from
  script-forge §6.5) in SKILL.md and `kosakata-profil.md`; the loudness
  verdict now requires the production-target context (a file targeted at
  −18 LUFS is judged against −18 first, not read as FAR against the −14
  platform reference); the unpublished internal candidate registry is no
  longer referenced by path. No rule changes.
- **1.0.0** (2026-12-02) — initial release: merged VO + BGM + SFX analyzer
  in one skill (per the user's merge decision); measurement backbone
  absorbed (rewritten, MIT) from open-source audio-diagnosis and
  loudness-analysis skills, SFX cue-function taxonomy absorbed (MIT), and
  music section/density analysis method adapted (rewritten) from an
  AGPL-licensed music-intelligence skill.

## License

Proprietary — all rights reserved. See `LICENSE`.
