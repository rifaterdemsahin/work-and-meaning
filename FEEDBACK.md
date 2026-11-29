# 📝 FEEDBACK: Why 2027 Will Break Traditional Careers

Carried-over rules and review rounds for the video. Process: [MASTER_SPEC.md](MASTER_SPEC.md) §0b item 3.

---

## Carried-over rules

1. **Core message throughout:** AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it (§0, §4 rule 10).
2. **Review tool is the home page:** version picker, timecoded notes, 🗺️ Stages with copy prompts (`/` and `/review.html`).
3. **No text under 28 px floor:** keeps typography clean and legible on mobile displays.
4. **All claims primary-sourced:** verified with BLS, UK Parliamentary historical records, WEF, and foundational AI papers.
5. **Phase 1 is strictly free:** Kokoro TTS `bm_george` with estimated word cues; no paid fal.ai or ElevenLabs calls before the spend gate.

---

## Review rounds

### Draft v1 (2026-11-29)

- **Input:** Reverse-engineered from YouTube `wc6-X5Z4hpk` ("Why 2027 Will Break Traditional Careers | Tony Robbins").
- **Output:** `renders/draft-v1.mp4` (6:07, 367.7 s, 16 scenes).
- **Audio:** Kokoro TTS `bm_george`, -19.1 LUFS integrated loudness.
- **QA:** `hyperframes check` 0 errors, 54/54 WCAG AA contrast compliant.
- **Rules structured:**
  1. Master the Acceleration ($1T commercial carrot vs geopolitical stick)
  2. Build Agency, Not Credentials (shipped code beats static degrees)
  3. Retool Before the Shock (proactive automation before enterprise downsizing)
  4. Learn to Build and Fix What Breaks (the enduring human moat)
- **Status:** Shipped to local preview player and review tool; waiting at the spend gate.

### Draft v2 (2026-11-29) — Your notes on draft-v1

1. **[00:00.0] S01 · other · SHOULD**: `jkl` buttons should work in the review tool → **Done**: added `J` (−5 s), `K` (play/pause), and `L` (+5 s) shortcuts to both `/review.html` and `/player.html`.
2. **[00:52.0] S03 · visual · SHOULD**: Creator photo `assets/rifat erdem sahin.jpeg` → **Done**: checked out from repo, resized `assets/me.jpg` (78 KB under 2 MB HyperFrames inline limit), rendered circular photo avatar in `s03`, and documented in `MASTER_SPEC.md`.
3. **[02:51.3] S08 · visual · SHOULD**: Mention our Skool courses as a banner here → **Done**: added full-width teal Delivery Pilot Skool courses banner (`skool.com/delivery-pilot-8938`) at the bottom of `s08`.
4. **[04:13.8] S12 · other · SHOULD**: Space bar should start and stop play in the player and review tool, and add to `MASTER_SPEC.md` → **Done**: fixed `Space` in both `review.html` and `player.template.html` (works even when the `<video>` or a button has focus) and documented in `MASTER_SPEC.md`.
5. **[05:56.3] S16 · visual · SHOULD**: Update CTA to Skool (`https://www.skool.com/delivery-pilot-8938`) instead of GitHub, plus timecode-independent note option in the review tool → **Done**: updated `s16` visual and voiceover to `https://www.skool.com/delivery-pilot-8938`, and added `🌐 No timecode` checkbox (`G` shortcut) in `review.html`.
6. **[Additional] Top Menu Script Page (`/script.html`)**: Added `🎙️ Script` (`/script.html`) to the top navigation bar across all pages (`review.html`, `player.html`, `script.html`, `pipeline.html`, `claims.html`, `cost.html`), showing the latest version, what changed, scene-level word diffs against the previous draft, clean read-through mode, and a synced feedback panel.

### Draft v3 (2026-11-29) — Stage 3 Paid Build ($1.35 of $4.00 cap)

- **Narration trimmed before TTS:** Compressed from 5,295 chars (792 words) to **4,322 chars (674 words)** across 16 scenes (saving ~18% on TTS and tightening pacing from 6:09 to 5:08).
- **ElevenLabs Voice (`George`):** 16 calls (`$0.43`), with exact character/word timestamps (`assets/vo-NN.words.json`) driving `WORD_CUES` in `scripts/scenes.py` and `captions/en.srt`.
- **Keyframes locked before video:** Generated 2 stills (`assets/media/s01.png`, `assets/media/s09.png`) with `fal-ai/nano-banana-2` (`$0.16`), visually verified for zero text/artifacts, then animated into 2 × 5 s clips with `fal-ai/kling-video/v2.5-turbo/pro/image-to-video` (`$0.70`) and extended to scene length (`19.1s`, `20.2s`) for free (`--extend`).
- **Hero clip reuse:** Reused cockpit above clouds at dusk on `s16` CTA close from `november-2026-last-video` (`$0.00`, saved `$0.78`).
- **Single music track:** Generated one 180 s documentary underscore with `cassetteai/music-generator` (`$0.06`), looped with a 6 s crossfade and side-chain ducked under the voice (`assets/music.mp3`, 305.0 s).
- **Output:** `renders/draft-v3.mp4` (`5:07.65`, 307.65 s). Waiting for Stage 4 polish review.

### Draft v4 / Final (2026-11-29) — Your 3 polish notes on draft-v3

1. **[00:07.0] S01 · visual · SHOULD**: The boxes in the middle need a background → **Done**: added solid dark navy background (`rgba(10,16,32,.92)` + deep shadow) to both cards and the middle arrow connector pill in `s01` (and `#s01 .card, #s09 .card, #s16 .card` in `composition.css`) so the hero background footage never bleeds through the card text.
2. **[00:12.3] S01 · visual · SHOULD**: Both boxes need backgrounds → **Done**: both `q1` (left orange-bordered card) and `q2` (right teal-bordered card) plus the center connector box now have opaque `rgba(10,16,32,.92)` backgrounds (`$0.00` layout change).
3. **[04:45.3] S15 · visual · SHOULD**: Use graphics at each rule → **Done**: added custom `116×116` SVG graphics inside each of the 4 rule cards in `s15` (Rule 1 exponential velocity vector curve, Rule 2 `>_` deployed code terminal, Rule 3 ascending retool bar chart, Rule 4 gear & wrench repair emblem).
4. **[YouTube Replacement]**: Rendered new delivery `renders/final.mp4` (`draft-v4.mp4`), uploaded the updated video to YouTube scheduled for `2026-12-03 19:00 UTC`, verified processing, and permanently deleted the old YouTube video (`fhD_0bzq58U`) via `publish_youtube.py delete fhD_0bzq58U --go`.
