# work-and-meaning · Why 2027 Will Break Traditional Careers

| | |
|---|---|
| 📝 **Review + versions (local preview)** | [http://localhost:31000/](http://localhost:31000/) · [review.html](http://localhost:31000/review.html) |
| ▶️ **Player** | [http://localhost:31000/player.html](http://localhost:31000/player.html) |
| 🎙️ **Interactive Script & Diff** | [http://localhost:31000/script.html](http://localhost:31000/script.html) · [FINAL_SCRIPT.md](FINAL_SCRIPT.md) |
| 🎬 **Draft MP4s** | [renders/draft-v3.mp4](http://localhost:31000/renders/draft-v3.mp4) (`5:08`, latest paid build) · [renders/draft-v2.mp4](http://localhost:31000/renders/draft-v2.mp4) (`6:09`) · [renders/draft-v1.mp4](http://localhost:31000/renders/draft-v1.mp4) (`6:07`) |
| 📺 **Source Video** | [Why 2027 Will Break Traditional Careers \| Tony Robbins](https://youtu.be/wc6-X5Z4hpk) |
| 🧭 **Master Spec** | [MASTER_SPEC.md](MASTER_SPEC.md) |
| 📐 **Video Spec** | [SPEC.md](SPEC.md) · 📝 [FEEDBACK.md](FEEDBACK.md) |
| 📊 **Pipeline & Claims** | [pipeline.html](http://localhost:31000/pipeline.html) · [claims.html](http://localhost:31000/claims.html) · [cost.html](http://localhost:31000/cost.html) |

---

## 🎯 Project Overview & Goal

We are reviewing and reverse-engineering the video:
**[https://youtu.be/wc6-X5Z4hpk](https://youtu.be/wc6-X5Z4hpk)**: *"Why 2027 Will Break Traditional Careers | Tony Robbins"*.

Using the **Master Spec**:
**[https://github.com/rifaterdemsahin/transformers/blob/main/MASTER_SPEC.md](https://github.com/rifaterdemsahin/transformers/blob/main/MASTER_SPEC.md)**.

### Goal & Execution Law
Execute the master spec to reach the **initial draft (draft-v1)** in the "Chart-Paper Explainer" video style (16:9, 1920×1080, 30 fps, voice-led data explainer with light chart paper for analytical data and dark cockpit for turning points, rules, and close).

Core message embedded across all stages:
> **AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it.**

---

## 🗺️ Stages and Progress Tracker

| Stage | Status | Description | Deliverables |
|---|---|---|---|
| **Stage 0: Research & Source Intake** | ✅ Complete | Ingested source video `wc6-X5Z4hpk`, extracted audio, and transcribed with Whisper. | `transcripts/wc6-X5Z4hpk.{txt,srt,vtt,json,tsv}` |
| **Stage 1: Reverse-Engineering & SPEC** | ✅ Complete | Extracted single thesis, claims, numbers, and primary sources into video spec. | [SPEC.md](SPEC.md), `perf/claims.json` |
| **Stage 2: Scripting & Read-through** | ✅ Complete | Authored 16-scene voiceover script (35–60 words/scene, hook in 12s, 4 rules, recap, CTA). | `scripts/vo.json`, [FINAL_SCRIPT.md](FINAL_SCRIPT.md) |
| **Stage 3: Free Voiceover (Kokoro)** | ✅ Complete | Synthesized voiceover lines with Kokoro TTS (`bm_george`), measured exact scene durations. | `assets/vo-*.wav`, `assets/vo.durations.json` |
| **Stage 4: Composition & Design System** | ✅ Complete | Built scenes in `scripts/scenes.py` using chart-paper & cockpit design system. | `index.html`, [player.html](player.html), `scenes.json` |
| **Stage 5: QA & Initial Draft Render** | ✅ Complete | Passed `hyperframes check` (0 errors, 54/54 WCAG AA contrast). Rendered 1080p draft MP4. | [renders/draft-v1.mp4](renders/draft-v1.mp4) (6:07, 39.7 MB) |
| **Stage 6: Review Suite & Spend Gate** | ✅ Complete | Generated review dashboard, cost tracker ($0 spent), pipeline tracker, and verified in Chrome. | [review.html](review.html), [pipeline.html](pipeline.html), [cost.html](cost.html) |

---

## 🧭 Four Rules of the 2027 Shift

1. **Rule 1: Master the Acceleration** — Understand the dual engines: the $1T commercial carrot and the geopolitical AI race.
2. **Rule 2: Build Agency, Not Credentials** — 4-year degree syllabi lag production models; shipped code and deployed agents win.
3. **Rule 3: Retool Before the Shock** — 8.7 million jobs were lost in 2008 before workers could adapt; proactively automate today.
4. **Rule 4: Learn to Build and Fix What Breaks** — Surface prompting is a commodity; system architecture, debugging, and production recovery are the moat.

---

## 🛠️ Local Development & Preview

Run local server on port > 30000:
```bash
python3 -m http.server 31000
```

Open in Google Chrome:
```bash
open -a "Google Chrome" http://localhost:31000/review.html
open -a "Google Chrome" http://localhost:31000/player.html
```

Rebuild pipeline:
```bash
python3 scripts/make_vo.py && python3 scripts/build_composition.py && python3 scripts/make_final_script.py
```
