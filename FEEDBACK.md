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
