"""Reusable CTA end card (Delivery Pilot on Skool) over the cockpit-at-dusk clip.
Paste into scripts/scenes.py as the LAST scene; rename the id to the last sNN; copy cockpit-dusk.mp4 to assets/media/<id>.mp4."""
# 15 ── CTA (dark, centred) ──────────────────────────────────────────────────
S.append(dict(id="s15", dark=True, rule=0, kick="", media={"kind": "bg"}, html="""
<div class="bgshade light"></div>
<div class="cta c-cta">
  <div class="skl" style="display:inline-block;background:#FFFFFF;border-radius:22px;padding:16px 34px;margin-bottom:22px"><img src="assets/media/src/logo-skool.png" style="height:72px;display:block"></div>
  <div class="cta-kicker mono">🎓 DELIVERY PILOT ON SKOOL</div>
  <div class="cta-title">Build &amp; fix AI</div>
  <div class="cta-sub">Free for students · link in the description</div>
  <div class="cta-row"><span class="cta-pill">JOIN ON SKOOL ↗</span></div>
  <div class="cta-link mono">skool.com/delivery-pilot-8938</div>
</div>
<div class="sub center bye" style="left:0;width:1920px;max-width:none;text-align:center;top:930px;color:#9FB3BD">✈️ See you in the cockpit.</div>
""", anims=[(".c-cta", "rise", 0.05, None), (".bye", "fade", "w:cockpit", .8)]))
