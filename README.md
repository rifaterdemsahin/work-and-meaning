# work-and-meaning · Why 2027 Will Break Traditional Careers

| | |
|---|---|
| 📝 **Review + versions (local preview)** | [http://localhost:31000/](http://localhost:31000/) · [review.html](http://localhost:31000/review.html) |
| ▶️ **Player** | [http://localhost:31000/player.html](http://localhost:31000/player.html) |
| 🎬 **Draft MP4** | [renders/draft-v1.mp4](http://localhost:31000/renders/draft-v1.mp4) |
| 📺 **Source Video** | [Why 2027 Will Break Traditional Careers \| Tony Robbins](https://youtu.be/wc6-X5Z4hpk) |
| 🧭 **Master Spec** | [MASTER_SPEC.md](https://github.com/rifaterdemsahin/transformers/blob/main/MASTER_SPEC.md) |
| 📐 **Video Spec** | [SPEC.md](SPEC.md) · 🎙️ [FINAL_SCRIPT.md](FINAL_SCRIPT.md) · 📝 [FEEDBACK.md](FEEDBACK.md) |
| 📊 **Pipeline & Claims** | [pipeline.html](http://localhost:31000/pipeline.html) · [claims.html](http://localhost:31000/claims.html) · [cost.html](http://localhost:31000/cost.html) |

---

## 🎯 Project Overview & Goal

We are reviewing and reverse-engineering the video:
**[https://youtu.be/wc6-X5Z4hpk](https://youtu.be/wc6-X5Z4hpk)**: *"Why 2027 Will Break Traditional Careers | Tony Robbins"*.

Using the **Master Spec**:
**[https://github.com/rifaterdemsahin/transformers/blob/main/MASTER_SPEC.md](https://github.com/rifaterdemsahin/transformers/blob/main/MASTER_SPEC.md)**.

### Goal & Execution Law
Execute the master spec to reach the **initial draft (draft-v1)** in the "Chart-Paper Explainer" video style (16:9, 1080p, voice-led data explainer with light chart paper for data and dark cockpit for pivotal turns).

Core message embedded in all stages:
> **AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it.**

---

## 🗺️ Stages and Progress Tracker

| Stage | Status | Description | Deliverables |
|---|---|---|---|
| **Stage 0: Research & Source Intake** | ✅ In Progress | Ingest source video `wc6-X5Z4hpk`, extract audio, transcribe with Whisper. | `transcripts/wc6-X5Z4hpk.*` |
| **Stage 1: Reverse-Engineering & SPEC** | ⏳ Pending | Extract single thesis, data claims, numbers, source verification. | `SPEC.md`, `claims.json` |
| **Stage 2: Scripting & Read-through** | ⏳ Pending | Write scene-by-scene script (35–60 words/scene, hook in 12s, rules, CTA). | `scripts/vo.json`, `FINAL_SCRIPT.md` |
| **Stage 3: Free Voiceover (Kokoro)** | ⏳ Pending | Synthesize voiceover lines with Kokoro TTS, measure scene durations. | `assets/vo-*.wav`, `vo.durations.json` |
| **Stage 4: Composition & Design System** | ⏳ Pending | Construct scenes in `scenes.py`, compile HyperFrames HTML & web player. | `index.html`, `player.html`, `scenes.json` |
| **Stage 5: QA & Initial Draft Render** | ⏳ Pending | HyperFrames validation, scene frame snapshots, render draft-v1 MP4. | `renders/draft-v1.mp4` |
| **Stage 6: Review Suite & Spend Gate** | ⏳ Pending | Local review tools (review UI, pipeline, cost log), verify in Google Chrome. | `review.html`, `pipeline.html`, `cost.html` |

---

## 🛠️ Local Development & Preview

Run local server on port > 30000:
```bash
python3 -m http.server 31000
```
Open in Google Chrome:
```bash
open -a "Google Chrome" http://localhost:31000
```
Rebuild pipeline:
```bash
python3 scripts/make_vo.py && python3 scripts/build_composition.py && python3 scripts/make_final_script.py
```
