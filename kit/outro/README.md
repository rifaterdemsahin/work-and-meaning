# 🎬 Reusable outro kit: Delivery Pilot CTA end card

Used in: november-2026-last-video (origin of the clip), work-and-meaning (s16), local-ai-vs-claude (s15).

| File | What |
|---|---|
| `cockpit-dusk.mp4` | 10 s, 1920×1080 cockpit above clouds at dusk (Kling v2.1 standard, paid once in november-2026-last-video). **Reuse free** via `"reuse"` in `scripts/media.json` |
| `outro_scene.py` | the scene markup: dark scene, `media={"kind": "bg"}`, `bgshade light`, centred `.cta` card (🎓 kicker, *Build & fix AI*, free for students, JOIN ON SKOOL pill, skool.com/delivery-pilot-8938) + “✈️ See you in the cockpit.” |
| `outro.css` | `.cta*` styles, `.bgshade`, the transparent-scene rule and the opaque CTA card over video |
| `outro_vo.json` | the voice line (≈ 30 words, ≈ 9 s with ElevenLabs George) |

## Use it in a new video (free)
1. Append `outro_scene.py` as the last scene in `scripts/scenes.py` and set its `id` (e.g. `s16`).
2. Add the line from `outro_vo.json` to `scripts/vo.json` with the same id. Voice it with Kokoro in Phase 1 and ElevenLabs in Phase 2 (`--only sNN`).
3. Add `{"id": "sNN", "seconds": "10", "reuse": "../work-and-meaning/kit/outro/cockpit-dusk.mp4"}` to `scripts/media.json`, or copy the clip to `assets/media/sNN.mp4`.
3b. Copy `logo-skool.png` to `assets/media/src/logo-skool.png` (the Skool logo sits on a white pill at the top of the CTA card, creator's rule 2026-11-30).
4. Add `outro.css` to `scripts/composition.css` with `#sNN`.
5. Build, then check the snapshot: the CTA card is opaque (`rgba(10,16,32,.86)`), centred, the Skool logo is visible on its white pill, and the link reads `skool.com/delivery-pilot-8938`.
