"""Scene markup + reveal cues for "Why 2027 Will Break Traditional Careers | Tony Robbins Explainer".

anims: (selector inside scene, kind, fraction of the scene's VO, extra)
  kinds: rise | riseX | pop | fade | grow | growX | drain | draw(extra=seconds)
         count(extra=[to, prefix, suffix, decimals, from?]) | to(extra={gsap vars}) | ride(extra=[path selector, seconds])
  "sel@n" picks the n-th match (0-based).
rule: which of the four rules the scene belongs to (drives the bottom tracker); 0 = none, 5 = all (recap)
"""
import pathlib as _pl

def rule_banner(n, title):
    return f'<div class="rule-banner"><span class="rn">RULE {n}</span><span class="rt">{title}</span></div>'

S = []

# 01 ── HOOK: the twenty twenty-seven career cliff (dark) ──────────────────────
S.append(dict(id="s01", dark=True, rule=0, kick="2027 CAREER SHOCK", media={"kind": "bg"}, html="""
<div class="bgshade"></div>
<div class="h">By <strong>2027</strong>, the traditional career ladder fractures.</div>
<div class="card q1" style="left:96px;top:340px;width:760px;height:490px;border-color:#E5470E;background:rgba(10,16,32,.92);box-shadow:0 24px 60px rgba(0,0,0,.6)">
  <div class="mono or" style="font-size:28px">⚠️ TONY ROBBINS WARNING</div>
  <h3 style="margin-top:28px;font-size:52px;line-height:1.2">“Jobs are not just money.<br>Jobs are human meaning.”</h3>
  <p style="margin-top:24px;font-size:28px;color:#8FA3B0">Machines are moving into cognitive territory.</p>
</div>
<svg width="220" height="120" viewBox="0 0 220 120" style="position:absolute;left:876px;top:525px">
  <rect x="8" y="18" width="204" height="84" rx="20" fill="#0A1020" fill-opacity="0.92" stroke="#0BB5A4" stroke-width="3"/>
  <path class="arr" pathLength="1" d="M36 60 L182 60 M154 38 L182 60 L154 82" fill="none" stroke="#0BB5A4" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="card q2" style="left:1116px;top:340px;width:708px;height:490px;border-color:#0BB5A4;background:rgba(10,16,32,.92);box-shadow:0 24px 60px rgba(0,0,0,.6)">
  <div class="mono tl" style="font-size:28px">📉 PREVIOUS CRASH vs NOW</div>
  <div class="num tl c1" style="font-size:140px;margin-top:20px;line-height:1">8.7M</div>
  <p style="font-size:28px;margin-top:16px;color:#EAF2F5">Jobs lost in 2008. The coming AI transition outpaces it in both speed and scope.</p>
</div>
""", anims=[(".q1", "rise", 0.05, None), (".arr", "draw", 0.35, 1.0), (".q2", "rise", 0.45, None), (".c1", "count", 0.55, [8.7, "", "M", 1])]))

# 02 ── REFRAME: work is meaning, not just payroll (paper) ───────────────────
S.append(dict(id="s02", dark=False, rule=0, kick="THE REFRAME", html="""
<div class="h">Stop asking if AI will replace you. Ask: <em>how high does the bar rise?</em></div>
<div class="card c-left" style="left:96px;top:340px;width:820px;height:460px">
  <div class="mono gr" style="font-size:28px">❌ THE PASSIVE ASSUMPTION</div>
  <div style="font-size:46px;font-weight:700;margin-top:24px;color:#5F6A7D;text-decoration:line-through">Jobs are just a monthly paycheck.</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">When machines outwork us, identity, self-worth, and agency vanish.</p>
</div>
<div class="card c-right" style="left:960px;top:340px;width:864px;height:460px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">✅ THE BUILDER MANDATE</div>
  <div style="font-size:46px;font-weight:700;margin-top:24px;color:#08897C">Work is agency, craftsmanship &amp; purpose.</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">We must <strong>build with AI</strong> and learn to <strong>fix it when it breaks</strong>.</p>
</div>
<div class="promise" style="position:absolute;left:96px;top:840px;display:flex;align-items:center;gap:18px">
  <span class="num tl" style="font-size:64px;font-weight:800">4</span>
  <span class="mono" style="font-size:28px;font-weight:700;letter-spacing:.08em">SURVIVAL RULES FOR 2027</span>
</div>
""", anims=[(".c-left", "rise", 0.05, None), (".c-right", "rise", 0.4, None), (".promise", "pop", 0.8, None)]))

# 03 ── CREATOR INTRO: Hi, I'm Rifat ──────────────────────────────────────────
_photo = next((p for p in ["assets/me.jpg", "assets/rifat erdem sahin.jpeg", "assets/me.png"] if (_pl.Path(__file__).resolve().parent.parent / p).exists()), None)
_avatar = (f'<div class="avatar photo" style="background-image:url(\'{_photo}\')"></div>' if _photo else
           '<div class="avatar"><span>RES</span></div>')
S.append(dict(id="s03", dark=False, rule=0, kick="QUICK INTRO", html=f"""
<div class="intro-card">
  {_avatar}
  <div class="intro-text">
    <div class="hi">Hi, I'm <span class="tl">Rifat</span> <span class="wave">👋</span></div>
    <div class="fullname">Rifat Erdem Sahin · 📍 United Kingdom</div>
    <div class="worked mono">I'VE WORKED FOR</div>
    <div class="cos">
      <div class="co k1">IBM</div><div class="co k2">Microsoft</div><div class="co k3">Goldman Sachs</div>
      <div class="co k4">Accenture</div><div class="co k5">Capgemini</div><div class="co more">+ more</div>
    </div>
    <div class="ichip c3">🛠️ Now I help people build &amp; fix AI systems</div>
  </div>
</div>
<div class="mission">Mastering agentic systems to <strong>lead in this new economy</strong>.</div>
<div class="own-views mono" data-layout-ignore>VIEWS ARE MY OWN</div>
""", anims=[(".intro-card", "rise", 0.02, None), (".avatar", "pop", 0.06, None),
            (".fullname", "fade", 0.12, .6), (".worked", "fade", 0.3, .5),
            (".k1", "pop", 0.32, None), (".k2", "pop", 0.36, None), (".k3", "pop", 0.4, None),
            (".k4", "pop", 0.44, None), (".k5", "pop", 0.48, None), (".more", "pop", 0.52, None),
            (".c3", "riseX", 0.65, None), (".mission", "rise", 0.75, None), (".own-views", "fade", 0.9, .6)]))

# 04 ── HISTORICAL DATA: when transitions move too fast ──────────────────────
S.append(dict(id="s04", dark=False, rule=0, kick="HISTORICAL PRECEDENTS", html="""
<div class="h">When revolutions move too fast, <em>disruption turns violent</em>.</div>
<div class="card h1" style="left:96px;top:340px;width:820px;height:450px">
  <div class="mono or" style="font-size:28px">🇬🇧 1812 · THE LUDDITE REVOLT</div>
  <h3 style="font-size:48px;margin-top:20px">Mechanized Knitting Frames</h3>
  <p style="font-size:28px;margin-top:16px">Textile workers smashed machines with hammers. Parliament passed capital punishment to protect economic expansion.</p>
</div>
<div class="card h2" style="left:960px;top:340px;width:864px;height:450px">
  <div class="mono or" style="font-size:28px">🌾 1830 · THE SWING RIOTS</div>
  <h3 style="font-size:48px;margin-top:20px">Agricultural Threshers</h3>
  <p style="font-size:28px;margin-top:16px">Threshing machines wiped out harvest wages overnight. Riots spread across England because workers had zero time to adjust.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:830px;font-size:36px;font-weight:700;color:#C2410C" data-layout-allow-overlap>
  ⚡ Past transitions took 100 years. Today's AI transition is compressed into 36 months.
</div>
""", anims=[(".h1", "rise", 0.08, None), (".h2", "rise", 0.45, None), (".sub-alert", "fade", 0.8, None)]))

# 05 ── RULE 1: Master the Acceleration (dark) ────────────────────────────────
S.append(dict(id="s05", dark=True, rule=1, kick="FOUNDATION LAW", html=rule_banner(1, "Master the Acceleration 🚀") + """
<div class="card c-carrot" style="left:96px;top:340px;width:820px;height:480px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">🥕 THE COMMERCIAL CARROT</div>
  <div class="num tl" style="font-size:120px;margin-top:20px;line-height:1">$1T+</div>
  <p style="font-size:28px;margin-top:16px;color:#EAF2F5">The enterprise value unlocked by winning frontier AGI and enterprise automation.</p>
</div>
<div class="card c-stick" style="left:960px;top:340px;width:864px;height:480px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">🗡️ THE GEOPOLITICAL STICK</div>
  <div style="font-size:52px;font-weight:800;margin-top:32px;color:#E5470E">Global AI Supremacy</div>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">If Western tech hesitates, rival powers advance. Safety and retraining are pushed aside.</p>
</div>
""", anims=[(".c-carrot", "rise", 0.15, None), (".c-stick", "rise", 0.5, None)]))

# 06 ── WHITE COLLAR REALITY: cognitive inversion ────────────────────────────
S.append(dict(id="s06", dark=False, rule=1, kick="COGNITIVE INVERSION", html="""
<div class="h">We expected physical labor to fall first. <em>Cognitive labor fell first.</em></div>
<div class="card f1" style="left:96px;top:340px;width:540px;height:460px">
  <div class="mono tl" style="font-size:28px">💻 CODE &amp; DEV</div>
  <div class="num tl" style="font-size:80px;margin-top:20px">80%+</div>
  <p style="font-size:28px;margin-top:10px">Repetitive boilerplate, unit tests, and routine refactoring handled by autonomous coding agents.</p>
</div>
<div class="card f2" style="left:676px;top:340px;width:540px;height:460px">
  <div class="mono or" style="font-size:28px">⚖️ LEGAL &amp; FINANCE</div>
  <div class="num or" style="font-size:80px;margin-top:20px">0 SEC</div>
  <p style="font-size:28px;margin-top:10px">Quantitative analytics, contract audits, and due diligence synthesized in seconds, cutting analyst floors.</p>
</div>
<div class="card f3" style="left:1256px;top:340px;width:568px;height:460px">
  <div class="mono tl" style="font-size:28px">🎧 SUPPORT TRIAGE</div>
  <div class="num tl" style="font-size:80px;margin-top:20px">5,000</div>
  <p style="font-size:28px;margin-top:10px">Customer service seats replaced by conversational agents with near-zero marginal operating cost.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:840px;font-size:32px;font-weight:700;color:#0E1626" data-layout-allow-overlap>
  The traditional white-collar entry ramp is vanishing.
</div>
""", anims=[(".f1", "rise", 0.1, None), (".f2", "rise", 0.4, None), (".f3", "rise", 0.65, None)]))

# 07 ── FLEET LEARNING: the instant multiplier ───────────────────────────────
S.append(dict(id="s07", dark=False, rule=1, kick="EXPONENTIAL MULTIPLIER", html="""
<div class="h">Robotics isn't bound by human learning speeds. <em>Weights sync instantly.</em></div>
<div class="card r1" style="left:96px;top:340px;width:820px;height:460px">
  <div class="mono gr" style="font-size:28px">👤 HUMAN APPRENTICESHIP</div>
  <div style="font-size:52px;font-weight:800;margin-top:28px;color:#5F6A7D">10 Years per Person</div>
  <p style="font-size:28px;margin-top:20px">Every surgeon, machinist, and driver must learn from scratch through manual trial and error.</p>
</div>
<div class="card r2" style="left:960px;top:340px;width:864px;height:460px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">🤖 FLEET EMBODIED LEARNING</div>
  <div style="font-size:52px;font-weight:800;margin-top:28px;color:#08897C">1 Robot Learns = All Know It</div>
  <p style="font-size:28px;margin-top:20px">When one unit masters a manipulation task in a factory, the weights update across millions of units instantly.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:840px;font-size:32px;font-weight:700;color:#08897C" data-layout-allow-overlap>
  Zero-delay skill propagation transforms physical and digital economies simultaneously.
</div>
""", anims=[(".r1", "rise", 0.08, None), (".r2", "rise", 0.45, None), (".sub-alert", "fade", 0.8, None)]))

# 08 ── RULE 2: Build Agency, Not Credentials (dark) ──────────────────────────
S.append(dict(id="s08", dark=True, rule=2, kick="THE REPUTATION SHIFT", html=rule_banner(2, "Build Agency, Not Credentials 📜") + """
<div class="card c-cred" style="left:96px;top:310px;width:820px;height:430px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">📜 THE CREDENTIAL TRAP</div>
  <div style="font-size:44px;font-weight:700;margin-top:20px;color:#8FA3B0;text-decoration:line-through">4-Year Degree Syllabus</div>
  <p style="font-size:28px;margin-top:16px;color:#EAF2F5">By graduation day, static curricula are four model generations behind production realities.</p>
</div>
<div class="card c-agen" style="left:960px;top:310px;width:864px;height:430px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">🚀 THE AGENCY ADVANTAGE</div>
  <div style="font-size:44px;font-weight:800;margin-top:20px;color:#0BB5A4">Deployed Work &amp; Real Code</div>
  <p style="font-size:28px;margin-top:16px;color:#EAF2F5">High school builders who can ship AI agents are out-earning college graduates across tech.</p>
</div>
<div class="card skool-ban" style="left:96px;top:772px;width:1728px;height:150px;padding:24px 40px;border-color:#0BB5A4;background:rgba(11,181,164,.14);display:flex;align-items:center;justify-content:space-between" data-layout-allow-overlap>
  <div>
    <div class="mono tl" style="font-size:28px" data-layout-ignore>🎓 DELIVERY PILOT · HANDS-ON SKOOL COURSES (FREE FOR STUDENTS)</div>
    <div style="font-size:32px;font-weight:700;color:#EAF2F5;margin-top:6px" data-layout-ignore>Build real agentic workflows &amp; production projects → <span class="tl">skool.com/delivery-pilot-8938</span></div>
  </div>
  <div style="background:#0BB5A4;color:#0A1020;font:800 28px Inter,sans-serif;padding:16px 32px;border-radius:999px;white-space:nowrap" data-layout-ignore>JOIN SKOOL ↗</div>
</div>
""", anims=[(".c-cred", "rise", 0.15, None), (".c-agen", "rise", 0.45, None), (".skool-ban", "rise", 0.72, None)]))

# 09 ── PATTERN INTERRUPT: the post-work illusion (dark) ──────────────────────
S.append(dict(id="s09", dark=True, rule=2, kick="THE PSYCHOLOGICAL PITFALL", media={"kind": "bg"}, html="""
<div class="bgshade"></div>
<div class="h" style="font-size:68px;max-width:1600px">The “Post-Work Leisure Utopia” is a <em>dangerous illusion</em>.</div>
<div class="card p1" style="left:96px;top:360px;width:820px;height:460px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">🎮 THE PASSIVE COLLAPSE</div>
  <h3 style="font-size:48px;margin-top:24px;color:#E5470E">Comfort Without Agency</h3>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">Young adults detached from work fall into video games, isolation, and clinical depression. Passive consumption kills the soul.</p>
</div>
<div class="card p2" style="left:960px;top:360px;width:864px;height:460px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">⚡ HUMAN ESSENCE</div>
  <h3 style="font-size:48px;margin-top:24px;color:#0BB5A4">Humans Need Responsibility</h3>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">Meaning is born when you confront difficulty, solve real problems, and contribute value to other people.</p>
</div>
""", anims=[(".p1", "rise", 0.1, None), (".p2", "rise", 0.5, None)]))

# 10 ── TIMELINE CONVERGENCE: the thirty-six month window ────────────────────
S.append(dict(id="s10", dark=False, rule=2, kick="THE FORECASTER CONSENSUS", html="""
<div class="h">Every credible forecaster points to the <em>same narrow window</em>.</div>
<div class="card t1" style="left:96px;top:340px;width:540px;height:460px">
  <div class="mono tl" style="font-size:28px">🔭 RAY KURZWEIL</div>
  <div class="num tl" style="font-size:84px;margin-top:20px">2029</div>
  <p style="font-size:28px;margin-top:10px">Human-level AGI predicted consistently since 1999. Accuracy track record unmatched in tech.</p>
</div>
<div class="card t2" style="left:676px;top:340px;width:540px;height:460px">
  <div class="mono or" style="font-size:28px">⚡ ELON MUSK</div>
  <div class="num or" style="font-size:84px;margin-top:20px">2026</div>
  <p style="font-size:28px;margin-top:10px">Compute scaling predicts smart AI exceeding individual human cognitive capabilities next year.</p>
</div>
<div class="card t3" style="left:1256px;top:340px;width:568px;height:460px">
  <div class="mono tl" style="font-size:28px">🧠 GEOFFREY HINTON</div>
  <div class="num tl" style="font-size:84px;margin-top:20px">&lt;36 MO</div>
  <p style="font-size:28px;margin-top:10px">Godfather of AI warns transition compression is unprecedented in human socioeconomic history.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:840px;font-size:32px;font-weight:700;color:#C2410C" data-layout-allow-overlap>
  The deadline is not distant decades. The shift culminates by 2027.
</div>
""", anims=[(".t1", "rise", 0.1, None), (".t2", "rise", 0.35, None), (".t3", "rise", 0.65, None)]))

# 11 ── RULE 3: Retool Before the Shock (dark) ────────────────────────────────
S.append(dict(id="s11", dark=True, rule=3, kick="EXECUTION STRATEGY", html=rule_banner(3, "Retool Before the Shock 🛠️") + """
<div class="card b-wait" style="left:96px;top:340px;width:820px;height:480px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">❌ THE WAITING STRATEGY</div>
  <div style="font-size:46px;font-weight:800;margin-top:24px;color:#E5470E">Corporate Restructuring</div>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">In 2008, 8.7 million people waited for guidance and were blindsided. Corporate HR will not protect your role.</p>
</div>
<div class="card b-build" style="left:960px;top:340px;width:864px;height:480px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">🛠️ THE ACTIVE STRATEGY</div>
  <div style="font-size:46px;font-weight:800;margin-top:24px;color:#0BB5A4">Daily Agent Integration</div>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">Automate your own routine tasks now. Master agent swarms, terminal tooling, and autonomous evaluation.</p>
</div>
""", anims=[(".b-wait", "rise", 0.15, None), (".b-build", "rise", 0.5, None)]))

# 12 ── AUTONOMOUS SYSTEMS: black boxes and hallucinations ────────────────────
S.append(dict(id="s12", dark=False, rule=3, kick="SYSTEM RELIABILITY", html="""
<div class="h">Autonomous agents drift. <em>Humans who inspect them hold the leverage.</em></div>
<div class="card a1" style="left:96px;top:340px;width:820px;height:460px">
  <div class="mono or" style="font-size:28px">⚠️ AUTONOMOUS DRIFT</div>
  <div style="font-size:46px;font-weight:700;margin-top:24px;color:#C2410C">Hallucinations &amp; Loops</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">Multi-agent swarms negotiate behind black boxes. Without verification harnesses, automated systems fail catastrophically.</p>
</div>
<div class="card a2" style="left:960px;top:340px;width:864px;height:460px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">🛡️ ARCHITECTURAL GOVERNANCE</div>
  <div style="font-size:46px;font-weight:800;margin-top:24px;color:#08897C">Auditing &amp; Repair</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">The highest-paid engineers of 2027 are not prompt writers; they are system architects who verify and repair broken pipelines.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:840px;font-size:32px;font-weight:700;color:#08897C" data-layout-allow-overlap>
  Reliability under real production load is the supreme competitive barrier.
</div>
""", anims=[(".a1", "rise", 0.08, None), (".a2", "rise", 0.45, None), (".sub-alert", "fade", 0.8, None)]))

# 13 ── THE HUMAN BRIDGE: purpose through craftsmanship ───────────────────────
S.append(dict(id="s13", dark=False, rule=3, kick="THE TIMELESS MOAT", html="""
<div class="h">When raw output becomes free, <em>human taste becomes invaluable.</em></div>
<div class="card c1" style="left:96px;top:340px;width:820px;height:460px">
  <div class="mono gr" style="font-size:28px">📦 WHAT AI MAKES CHEAP</div>
  <div style="font-size:48px;font-weight:700;margin-top:24px;color:#5F6A7D">Volume &amp; Synthesis</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">Infinite blog posts, endless stock illustrations, and generic code snippets have zero marginal cost.</p>
</div>
<div class="card c2" style="left:960px;top:340px;width:864px;height:460px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">💎 WHAT REMAINS SCARCE</div>
  <div style="font-size:48px;font-weight:800;margin-top:24px;color:#08897C">Discernment &amp; Taste</div>
  <p style="font-size:28px;margin-top:20px;color:#0E1626">Knowing what problem is worth solving, when to stop, and standing behind the integrity of the solution.</p>
</div>
<div class="sub-alert" style="position:absolute;left:96px;top:840px;font-size:32px;font-weight:700;color:#0E1626" data-layout-allow-overlap>
  Craftsmanship is not obsolete. AI supercharges the craftsman.
</div>
""", anims=[(".c1", "rise", 0.08, None), (".c2", "rise", 0.45, None), (".sub-alert", "fade", 0.8, None)]))

# 14 ── RULE 4: Learn to Build and Fix What Breaks (dark) ──────────────────────
S.append(dict(id="s14", dark=True, rule=4, kick="THE ULTIMATE MOAT", html=rule_banner(4, "Learn to Build and Fix What Breaks 🔧") + """
<div class="card c-prompt" style="left:96px;top:340px;width:820px;height:480px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">❌ COMMODITY PROMPTING</div>
  <div style="font-size:46px;font-weight:700;margin-top:24px;color:#8FA3B0;text-decoration:line-through">Just Asking Questions</div>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">Anyone can generate an initial text draft. Surface prompting offers no defensible competitive edge.</p>
</div>
<div class="card c-fixer" style="left:960px;top:340px;width:864px;height:480px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">🔧 THE SYSTEM FIXER</div>
  <div style="font-size:46px;font-weight:800;margin-top:24px;color:#0BB5A4">Architecture &amp; Recovery</div>
  <p style="font-size:28px;margin-top:20px;color:#EAF2F5">Diagnosing crashes, inspecting logs, tuning orchestrators, and guaranteeing production uptime.</p>
</div>
""", anims=[(".c-prompt", "rise", 0.15, None), (".c-fixer", "rise", 0.5, None)]))

# 15 ── CENTRED RECAP: four rules (paper) ──────────────────────────────────────
S.append(dict(id="s15", dark=False, rule=5, kick="THE 2027 PLAYBOOK", html="""
<div class="h" style="text-align:center;width:100%;left:0">Four rules to navigate <strong>2027 with confidence</strong>:</div>
<div class="rules center" style="top:310px;width:1728px;left:50%;transform:translateX(-50%);display:grid;grid-template-columns:1fr 1fr;gap:28px" data-layout-allow-overlap>
  <div class="card rcard r1" style="position:relative;height:250px;border-color:#08897C;display:flex;align-items:center;gap:28px;padding:30px 36px">
    <svg width="116" height="116" viewBox="0 0 116 116" style="flex:0 0 116px">
      <rect width="116" height="116" rx="24" fill="rgba(8,137,124,.10)" stroke="#08897C" stroke-width="3"/>
      <path d="M22 90 Q58 84 92 24" fill="none" stroke="#08897C" stroke-width="7" stroke-linecap="round"/>
      <path d="M72 24 L92 24 L92 44" fill="none" stroke="#08897C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="92" cy="24" r="6" fill="#E5470E"/>
    </svg>
    <div style="flex:1;min-width:0">
      <div class="mono tl" style="font-size:28px" data-layout-ignore>🚀 RULE 1 · VELOCITY</div>
      <div style="font-size:38px;font-weight:800;margin-top:6px;color:#0E1626">Master the Acceleration</div>
      <p style="font-size:28px;color:#5F6A7D;margin-top:6px">Ride the $1T+ wave instead of fighting it.</p>
    </div>
  </div>
  <div class="card rcard r2" style="position:relative;height:250px;border-color:#08897C;display:flex;align-items:center;gap:28px;padding:30px 36px">
    <svg width="116" height="116" viewBox="0 0 116 116" style="flex:0 0 116px">
      <rect width="116" height="116" rx="24" fill="rgba(8,137,124,.10)" stroke="#08897C" stroke-width="3"/>
      <rect x="20" y="24" width="76" height="68" rx="12" fill="#0E1626"/>
      <path d="M36 48 L48 58 L36 68" fill="none" stroke="#0BB5A4" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="56" y1="68" x2="78" y2="68" stroke="#0BB5A4" stroke-width="6" stroke-linecap="round"/>
    </svg>
    <div style="flex:1;min-width:0">
      <div class="mono tl" style="font-size:28px" data-layout-ignore>📜 RULE 2 · REPUTATION</div>
      <div style="font-size:38px;font-weight:800;margin-top:6px;color:#0E1626">Build Agency, Not Degrees</div>
      <p style="font-size:28px;color:#5F6A7D;margin-top:6px">Shipped agents beat static paper diplomas.</p>
    </div>
  </div>
  <div class="card rcard r3" style="position:relative;height:250px;border-color:#E5470E;display:flex;align-items:center;gap:28px;padding:30px 36px">
    <svg width="116" height="116" viewBox="0 0 116 116" style="flex:0 0 116px">
      <rect width="116" height="116" rx="24" fill="rgba(229,71,14,.10)" stroke="#E5470E" stroke-width="3"/>
      <rect x="24" y="64" width="16" height="30" rx="4" fill="#E5470E" opacity="0.45"/>
      <rect x="50" y="46" width="16" height="48" rx="4" fill="#E5470E" opacity="0.75"/>
      <rect x="76" y="24" width="16" height="70" rx="4" fill="#08897C"/>
    </svg>
    <div style="flex:1;min-width:0">
      <div class="mono or" style="font-size:28px" data-layout-ignore>🛠️ RULE 3 · TIMING</div>
      <div style="font-size:38px;font-weight:800;margin-top:6px;color:#0E1626">Retool Before the Shock</div>
      <p style="font-size:28px;color:#5F6A7D;margin-top:6px">Automate workflows before restructuring hits.</p>
    </div>
  </div>
  <div class="card rcard r4" style="position:relative;height:250px;border-color:#08897C;display:flex;align-items:center;gap:28px;padding:30px 36px">
    <svg width="116" height="116" viewBox="0 0 116 116" style="flex:0 0 116px">
      <rect width="116" height="116" rx="24" fill="rgba(8,137,124,.10)" stroke="#08897C" stroke-width="3"/>
      <circle cx="46" cy="58" r="18" fill="none" stroke="#0E1626" stroke-width="6" stroke-dasharray="18 8"/>
      <path d="M62 42 L88 68 M88 42 L62 68" stroke="#08897C" stroke-width="7" stroke-linecap="round"/>
      <circle cx="88" cy="68" r="7" fill="#08897C"/>
    </svg>
    <div style="flex:1;min-width:0">
      <div class="mono tl" style="font-size:28px" data-layout-ignore>🔧 RULE 4 · THE MOAT</div>
      <div style="font-size:38px;font-weight:800;margin-top:6px;color:#0E1626">Learn to Build and Fix AI</div>
      <p style="font-size:28px;color:#5F6A7D;margin-top:6px">Master architecture and production recovery.</p>
    </div>
  </div>
</div>
""", anims=[(".r1", "pop", 0.15, None), (".r2", "pop", 0.35, None), (".r3", "pop", 0.55, None), (".r4", "pop", 0.75, None)]))

# 16 ── CTA CLOSE: take the pilot seat (dark) ─────────────────────────────────
S.append(dict(id="s16", dark=True, rule=5, kick="START TODAY", media={"kind": "bg"}, html="""
<div class="bgshade"></div>
<div class="h" style="font-size:72px">Step up and take the <strong>pilot seat</strong>.</div>
<div class="card c-cta" style="left:96px;top:340px;width:1728px;height:480px;border-color:#0BB5A4">
  <div class="mono tl" style="font-size:28px">🎓 DELIVERY PILOT ON SKOOL · FREE FOR STUDENTS</div>
  <div style="font-size:56px;font-weight:800;margin-top:32px;color:#EAF2F5">Build and fix AI systems with us.</div>
  <p style="font-size:32px;margin-top:24px;color:#8FA3B0">Join our hands-on Skool courses, build autonomous workflows, and master the 2027 shift together.</p>
  <div style="margin-top:40px;display:flex;gap:24px;align-items:center">
    <div class="badge" style="background:#0BB5A4;color:#0A1020;padding:16px 32px;border-radius:12px;font-size:28px;font-weight:800">JOIN ON SKOOL ↗</div>
    <div class="badge" style="border:2px solid #0BB5A4;background:rgba(11,181,164,.12);color:#0BB5A4;padding:16px 32px;border-radius:12px;font-size:28px;font-family:'JetBrains Mono';font-weight:600">https://www.skool.com/delivery-pilot-8938</div>
  </div>
</div>
""", anims=[(".c-cta", "rise", 0.1, None)]))

# ── word cues: reveal on the spoken word (resolved from ElevenLabs character timestamps in Phase 2)
WORD_CUES = {
 "s01": {".q1": "w:robbins", ".arr": "w:identity", ".q2": "w:machines", ".c1": "w:machines"},
 "s02": {".c-left": "w:paycheck", ".c-right": "w:dignity", ".promise": "w:fix"},
 "s03": {".avatar": "w:rifat", ".fullname": "w:united", ".worked": "w:twenty", ".k1": "w:ibm", ".k2": "w:microsoft", ".k3": "w:goldman",
         ".k4": "w:accenture", ".k5": "w:capgemini", ".more": "w:capgemini", ".c3": "w:build", ".mission": "w:lead", ".own-views": "w:views"},
 "s04": {".h1": "w:twelve", ".h2": "w:thirty", ".sub-alert": "w:compressed"},
 "s05": {".c-carrot": "w:trillion", ".c-stick": "w:geopolitical"},
 "s06": {".f1": "w:eighty", ".f2": "w:legal", ".f3": "w:five"},
 "s07": {".r1": "w:ten", ".r2": "w:fleet", ".sub-alert": "w:zero"},
 "s08": {".c-cred": "w:four", ".c-agen": "w:builders", ".skool-ban": "w:skool"},
 "s09": {".p1": "w:passive", ".p2": "w:responsibility"},
 "s10": {".t1": "w:kurzweil", ".t2": "w:musk", ".t3": "w:hinton"},
 "s11": {".b-wait": "w:eight", ".b-build": "w:automate"},
 "s12": {".a1": "w:drift", ".a2": "w:architects", ".sub-alert": "w:repair"},
 "s13": {".c1": "w:cheap", ".c2": "w:discernment", ".sub-alert": "w:craftsman"},
 "s14": {".c-prompt": "w:commodity", ".c-fixer": "w:architecture"},
 "s15": {".r1": "w:acceleration", ".r2": "w:agency", ".r3": "w:retool", ".r4": "w:fix"},
 "s16": {".c-cta": "w:join"}
}

for _sc in S:
    _map = WORD_CUES.get(_sc["id"], {})
    _seen = {}
    _new = []
    for sel, kind, cue, extra in _sc["anims"]:
        c = _map.get(sel)
        if isinstance(c, list):
            i = _seen.get(sel, 0)
            _seen[sel] = i + 1
            c = c[i] if i < len(c) else None
        _new.append((sel, kind, c or cue, extra))
    _sc["anims"] = _new
