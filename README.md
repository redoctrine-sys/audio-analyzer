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

- **1.0.0** (2026-12-02) — initial release: merged VO + BGM + SFX analyzer
  in one skill (per the user's merge decision); measurement backbone
  absorbed (rewritten, MIT) from open-source audio-diagnosis and
  loudness-analysis skills, SFX cue-function taxonomy absorbed (MIT), and
  music section/density analysis method adapted (rewritten) from an
  AGPL-licensed music-intelligence skill.

## License

Proprietary — all rights reserved. See `LICENSE`.
