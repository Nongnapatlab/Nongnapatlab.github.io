"""Generate print/portfolio.html — an A4 portrait version of the portfolio for PDF export.

Run from the repo root:  python3 tools/build_pdf.py
Project text comes from build_projects.PROJECTS; edit it there.
Then print to PDF (Chrome: Cmd+P → Save as PDF, margins None, Background graphics on).
"""
import sys
from html import escape as e
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_projects import PROJECTS, ROOT  # noqa: E402

SITE = "https://nongnapatlab.github.io"

# per project: four landscape images (file names in assets/work/<slug>/)
PICKS = {
    "ncds": ["s-02.jpg", "s-06.jpg", "s-08.jpg", "s-09.jpg"],
    "dropout": ["s-12.jpg", "s-17.jpg", "s-20.jpg", "s-23.jpg"],
    "next-stop": ["a-01.jpg", "a-02.jpg", "a-03.jpg", "a-05.jpg"],
    "one-tu": ["s-03.jpg", "s-04.jpg", "s-05.jpg", "s-09.jpg"],
    "million-hair": ["s-09.jpg", "s-11.jpg", "s-14.jpg", "s-15.jpg"],
    "thailexkg": ["s-04.jpg", "s-05.jpg", "s-07.jpg", "s-10.jpg"],
    "thai-asr": ["s-02.jpg", "s-05.jpg", "s-07.jpg", "s-08.jpg"],
    "olist": ["s-07.jpg", "s-08.jpg", "s-12.jpg", "s-16.jpg"],
}

EXPERIENCE = [
    ("Jun – Aug 2026", "Data Science Intern", "EGAT, Power System Control Division",
     "Built an ensemble (XGBoost, LightGBM, LSTM) that forecasts electricity load 6 days ahead, every 30 minutes, for 5 regions, tuned with Optuna. Found a duplicated-data issue that skewed the 8 PM forecast by −1,527 MW; after the fix the error was +17 MW. Packaged it in Docker with cron, backfill and a watchdog so it runs 24/7.",
     ["Time series", "Optuna", "Docker"]),
    ("2024", "Data & Business Analyst", "Sports Club",
     "Analysed 9 years of revenue and built Excel dashboards the club committee used for planning.", ["Excel", "Dashboards"]),
    ("2024 – 2025", "PR Officer", "Student Committee, CIS", "Ran communications for faculty events.", []),
]

AWARDS = [
    ("blue", "2026", "Published paper", "Student dropout prediction — Asian Health, Science and Technology Reports 34(4), 4692."),
    ("coral", "2026", "AJCC 2026, Sapporo", "Presented the dropout prediction work."),
    ("yellow", "2026", "Top 10 · “เปิดคลังคำ พลิกคลังคิด” Hackathon", "ThaiLexKG with GraphRAG."),
    ("mint", "2025", "True CyberSafe × TrueMoney Hackathon", "Researcher & UX/UI designer."),
]

SKILLS = [
    ("Data & ML", ["Python", "Pandas", "scikit-learn", "XGBoost", "LightGBM", "LSTM", "Optuna"]),
    ("LLM & apps", ["RAG", "Typhoon", "Gemini", "Flask", "LINE Messaging API"]),
    ("Data stores & infra", ["SQL", "SQLite", "Neo4j", "Docker", "Nginx", "cron"]),
    ("Viz & design", ["Looker Studio", "Excel", "Leaflet", "Figma"]),
]

CSS = """
@page { size: A4; margin: 0; }
:root {
  --bg: #FFF7EC; --tint: #FCEBD8; --ink: #1C1A22; --muted: #5E5A66; --line: rgba(28,26,34,.14);
  --coral: #FF6B4A; --blue: #3B94E6; --yellow: #FFD23F; --lilac: #B9A6FF; --mint: #62D6A8; --pink: #FF9EC7;
  --display: "Bricolage Grotesque", "IBM Plex Sans Thai", system-ui, sans-serif;
  --body: "Inter", "IBM Plex Sans Thai", system-ui, sans-serif;
}
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin: 0; background: #8a8590; }
body { font: 400 10pt/1.5 var(--body); color: var(--ink); }
a { color: inherit; text-decoration: none; }
h1, h2, h3 { font-family: var(--display); margin: 0; line-height: 1.05; letter-spacing: -.02em; }
img { display: block; max-width: 100%; }

.page {
  width: 210mm; height: 297mm; margin: 0 auto 8mm; padding: 13mm 13mm 16mm;
  background: var(--bg); position: relative; overflow: hidden;
  display: flex; flex-direction: column; gap: 4.5mm; justify-content: space-between;
  break-after: page;
}
.page:last-child { break-after: auto; }
@media print { html, body { background: var(--bg); } .page { margin: 0; } }
.foot {
  position: absolute; left: 13mm; right: 13mm; bottom: 7mm;
  display: flex; justify-content: space-between; font-size: 7.5pt; color: var(--muted);
  border-top: 1px solid var(--line); padding-top: 2.5mm;
}
.foot b { font-family: var(--display); color: var(--ink); }
.foot b span { color: var(--coral); }

.eyebrow { font-size: 7.5pt; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin: 0; }
.h2 { font-size: 22pt; font-weight: 800; letter-spacing: -.035em; }
.h2 em { font-style: italic; font-weight: 400; color: var(--coral); }
.tags { display: flex; flex-wrap: wrap; gap: 1.5mm; }
.tags span { font-size: 7.5pt; font-weight: 500; padding: .6mm 2.6mm; border: 1.2px solid var(--ink); border-radius: 99px; }

/* ---------- cover ---------- */
.intro { display: grid; grid-template-columns: 1.25fr .75fr; gap: 9mm; align-items: center; margin-top: 4mm; }
.intro h1 { font-size: 46pt; font-weight: 800; letter-spacing: -.05em; margin: 3mm 0 2mm; }
.intro h1 .hl { background: linear-gradient(transparent 62%, var(--yellow) 62%, var(--yellow) 92%, transparent 92%); }
.intro .th { font-size: 11pt; color: var(--muted); margin: 0 0 4mm; }
.intro .lead { font-size: 11pt; margin: 0 0 5mm; }
.pill { display: inline-block; font-family: var(--display); font-weight: 800; font-size: 13pt; padding: .5mm 3.5mm; border-radius: 99px; transform: rotate(-2deg); background: var(--coral); }
.contact { list-style: none; padding: 0; margin: 0; display: grid; gap: 1.4mm; font-size: 9pt; }
.contact li { display: flex; gap: 3mm; }
.contact b { width: 16mm; font-weight: 600; color: var(--muted); font-size: 7.5pt; text-transform: uppercase; letter-spacing: .08em; padding-top: .6mm; }
.contact a { border-bottom: 1.5px solid var(--coral); }
.photo { position: relative; }
.photo__img { border-radius: 40mm 40mm 6mm 6mm; overflow: hidden; border: 2.5px solid var(--ink); box-shadow: 3mm 3mm 0 var(--ink); background: var(--blue); transform: rotate(2deg); }
.photo__img img { width: 100%; aspect-ratio: 3/4; object-fit: cover; object-position: center top; }
.badge { position: absolute; left: -7mm; bottom: 9mm; width: 24mm; height: 24mm; border-radius: 50%; background: var(--yellow); border: 2.5px solid var(--ink); display: grid; place-items: center; text-align: center; font: 800 7.5pt/1.1 var(--display); transform: rotate(-12deg); }
.sticker { position: absolute; font: 600 8pt var(--display); padding: .8mm 3mm; border: 2px solid var(--ink); border-radius: 99px; }
.sticker--a { top: 6mm; right: -4mm; background: var(--pink); transform: rotate(8deg); }
.sticker--b { bottom: -3mm; right: 4mm; background: var(--mint); transform: rotate(-5deg); }

.band { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; }
.band div { border: 2px solid var(--ink); border-radius: 4mm; padding: 3mm 3.5mm; box-shadow: 1.5mm 1.5mm 0 var(--ink); }
.band b { display: block; font: 800 15pt/1.1 var(--display); letter-spacing: -.03em; }
.band span { font-size: 7.5pt; }

.toc { display: grid; grid-template-columns: 1fr 1fr; gap: 2.5mm 6mm; }
.toc a { display: grid; grid-template-columns: 8mm 1fr auto; align-items: center; gap: 3mm; padding: 2.4mm 0; border-bottom: 1px solid var(--line); }
.toc i { font-style: normal; font: 800 9pt var(--display); width: 8mm; height: 8mm; border-radius: 50%; border: 1.8px solid var(--ink); display: grid; place-items: center; }
.toc strong { font: 600 10.5pt var(--display); display: block; }
.toc small { color: var(--muted); font-size: 7.5pt; }
.toc em { font-style: normal; font-size: 8pt; color: var(--muted); }

/* ---------- about page ---------- */
.job { display: grid; grid-template-columns: 30mm 1fr; gap: 5mm; padding: 3.5mm 0; border-top: 1px solid var(--line); }
.job:last-child { border-bottom: 1px solid var(--line); }
.job__when { font-size: 8pt; font-weight: 600; color: var(--coral); padding-top: .8mm; }
.job h3 { font-size: 12pt; font-weight: 600; margin-bottom: 1mm; }
.job h3 span { font-family: var(--body); font-size: 8.5pt; font-weight: 400; color: var(--muted); letter-spacing: 0; }
.job p { margin: 0 0 2mm; font-size: 9pt; }
.awards { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.award { border: 2px solid var(--ink); border-radius: 4mm; padding: 3.5mm 4mm; box-shadow: 1.5mm 1.5mm 0 var(--ink); }
.award:nth-child(odd) { transform: rotate(-.6deg); } .award:nth-child(even) { transform: rotate(.6deg); }
.award span { display: inline-block; font-size: 7pt; font-weight: 700; background: var(--ink); color: #fff; padding: .3mm 2.2mm; border-radius: 99px; margin-bottom: 1.5mm; }
.award h3 { font-size: 11pt; font-weight: 600; margin-bottom: 1mm; }
.award p { margin: 0; font-size: 8.5pt; }
.skills { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm 8mm; background: var(--tint); border-radius: 5mm; padding: 5mm 6mm; }
.skills h3 { font-size: 10pt; font-weight: 600; margin-bottom: 2mm; }
.edu { display: flex; justify-content: space-between; align-items: center; gap: 6mm; border: 2px solid var(--ink); border-radius: 5mm; padding: 4mm 5mm; background: var(--lilac); }
.edu h3 { font-size: 12pt; font-weight: 600; }
.edu p { margin: .5mm 0 0; font-size: 8.5pt; }
.edu b { font: 800 14pt var(--display); white-space: nowrap; }

/* ---------- project pages ---------- */
.p-head { border: 2.5px solid var(--ink); border-radius: 6mm; padding: 6mm 7mm; box-shadow: 2.5mm 2.5mm 0 var(--ink); position: relative; }
.p-num { position: absolute; right: 6mm; top: 4mm; font: 800 34pt/1 var(--display); opacity: .18; letter-spacing: -.04em; }
.meta { display: flex; flex-wrap: wrap; gap: 2mm; align-items: center; font-size: 7.5pt; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 2.5mm; }
.meta span + span::before { content: "·"; margin-right: 2mm; }
.meta .live { background: var(--ink); color: #fff; padding: .4mm 2.4mm; border-radius: 99px; letter-spacing: .04em; }
.meta .live::before { content: "● " !important; color: var(--mint); margin: 0 !important; }
.p-head h1 { font-size: 27pt; font-weight: 800; letter-spacing: -.04em; margin-bottom: 2.5mm; max-width: 150mm; }
.p-head p { margin: 0; font-size: 10pt; max-width: 165mm; }
.p-head .role { margin-top: 2.5mm; font-size: 8.5pt; font-weight: 600; }

.shot { border: 2px solid var(--ink); border-radius: 3.5mm; overflow: hidden; background: #fff; }
.shot img { width: 100%; aspect-ratio: 16/9; object-fit: cover; object-position: top; }
.p-stats { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; }
.p-stats li { border-radius: 3.5mm; padding: 2.5mm 4mm; display: flex; flex-direction: column; justify-content: center; }
.p-stats b { font: 800 15pt/1.1 var(--display); letter-spacing: -.03em; }
.p-stats span { font-size: 7.8pt; }

.p-secs { display: grid; gap: 5mm; }
.p-secs h2 { font-size: 11pt; font-weight: 600; margin-bottom: 1.2mm; display: flex; align-items: center; gap: 2mm; }
.p-secs h2::before { content: ""; width: 2.6mm; height: 2.6mm; border-radius: 50%; border: 1.5px solid var(--ink); }
.p-secs p { margin: 0; font-size: 8.8pt; line-height: 1.5; }

.p-gal { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm 4mm; }
.p-gal figure { margin: 0; }
.p-gal .shot { border-width: 1.5px; border-radius: 3mm; }
.p-gal figcaption { font-size: 7.5pt; color: var(--muted); margin-top: 1.2mm; line-height: 1.3; }
.p-bottom { display: flex; justify-content: space-between; align-items: flex-end; gap: 6mm; border-top: 1px solid var(--line); padding-top: 4mm; }
.links { display: flex; flex-wrap: wrap; gap: 2mm; justify-content: flex-end; }
.links a { font-size: 8pt; font-weight: 600; padding: 1.2mm 3.5mm; border-radius: 99px; border: 1.5px solid var(--ink); white-space: nowrap; }
.links a:first-child { background: var(--ink); color: #fff; }

.coral { background: var(--coral); } .blue { background: var(--blue); } .yellow { background: var(--yellow); }
.lilac { background: var(--lilac); } .mint { background: var(--mint); } .pink { background: var(--pink); }
.p-stats li { background: rgba(255,255,255,.55); border: 1.5px solid var(--ink); }
/* ---------- experience page ---------- */
.egat { border: 2.5px solid var(--ink); border-radius: 6mm; padding: 7mm 7mm 6mm; box-shadow: 2.5mm 2.5mm 0 var(--ink); background: #fff; }
.egat h3, .xcard h3 { font-size: 20pt; font-weight: 800; letter-spacing: -.035em; }
.org { margin: 1mm 0 3mm !important; font-size: 9.5pt; color: var(--muted); }
.egat p { margin: 0; font-size: 11pt; line-height: 1.6; }
.nums { margin-top: 0 !important; }
.nums { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; margin-top: 5mm; }
.nums div { background: var(--tint); border-radius: 3.5mm; padding: 4.5mm 4mm; }
.nums b { display: block; font: 800 17pt/1.1 var(--display); letter-spacing: -.03em; white-space: nowrap; }
.nums span { font-size: 7.8pt; }
.flow { display: grid; grid-template-columns: repeat(5, 1fr); gap: 5mm; }
.step { position: relative; border: 1.8px solid var(--ink); border-radius: 3.5mm; padding: 3.5mm; min-height: 30mm; }
.step b { display: block; font: 600 10pt var(--display); margin-bottom: 1mm; }
.step span { font-size: 7.5pt; line-height: 1.35; display: block; }
.step + .step::before { content: "→"; position: absolute; left: -4.6mm; top: 50%; transform: translateY(-50%); font: 800 11pt var(--display); }
.step.tint { background: var(--tint); }
.note { margin-top: 3.5mm !important; font-size: 7.5pt !important; color: var(--muted); font-style: italic; }
.xrow { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; }
.xcard { border: 2px solid var(--ink); border-radius: 5mm; padding: 5mm 5.5mm; box-shadow: 1.8mm 1.8mm 0 var(--ink); }
.xcard:nth-child(1) { background: var(--mint); } .xcard:nth-child(2) { background: var(--pink); }
.xcard h3 { font-size: 15pt; margin-top: 1.5mm; }
.xcard p { margin: 0 0 2.5mm; font-size: 9pt; }
.xcard .org { color: var(--ink); opacity: .75; }
.xcard .job__when { color: var(--ink); }
.awards--big { gap: 6mm; }
.awards--big .award { padding: 6mm 6mm; min-height: 40mm; }
.awards--big .award h3 { font-size: 15pt; margin: 1mm 0 2mm; }
.awards--big .award p { font-size: 9.5pt; }
.skills--big { padding: 7mm 8mm; gap: 7mm 10mm; }
#experience, #awards { justify-content: flex-start; gap: 7mm; }
.egat { flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
.xcard { min-height: 52mm; }
.awards--big { flex: 1.3; grid-auto-rows: 1fr; }
.awards--big .award { display: flex; flex-direction: column; justify-content: center; align-items: flex-start; }
.skills--big { flex: 1; align-content: center; }
.skills--big h3 { font-size: 12pt; margin-bottom: 3mm; }
.skills--big .tags span { font-size: 8.5pt; padding: 1mm 3.2mm; }
"""


def foot(n, total):
    return f'<footer class="foot"><b>nongnapat<span>.</span></b><span>{SITE.replace("https://", "")}</span><span>{n} / {total}</span></footer>'


def url(slug, href):
    return href if href.startswith("http") else f"{SITE}/assets/work/{slug}/{href}"


def captions(p):
    return {f: c for _, items in p["galleries"] for f, c in items}


def cover_page(total):
    toc = "".join(
        f'<a href="#{p["slug"]}"><i class="{p["color"]}">{i + 1}</i><span><strong>{e(p["title"])}</strong>'
        f'<small>{e(p["year"])} · {e(p["kind"])}</small></span><em>p. {i + 4}</em></a>'
        for i, p in enumerate(PROJECTS)
    )
    return f"""
<section class="page">
  <div class="intro">
    <div>
      <p class="eyebrow">Portfolio · Data Science &amp; Innovation · Thammasat University</p>
      <h1>Hi, I'm<br><span class="hl">Nongnapat.</span></h1>
      <p class="th">Nongnapat Sunontanam · นงนภัส สุนนทานาม</p>
      <p class="lead">Fourth-year student. I like projects where a model ends up inside something people actually use — a LINE bot, a dashboard, a daily forecast job. Looking for an internship.</p>
      <ul class="contact">
        <li><b>Email</b><a href="mailto:Nongnapat.sun@gmail.com">Nongnapat.sun@gmail.com</a></li>
        <li><b>Phone</b><a href="tel:+66807158992">080-715-8992</a></li>
        <li><b>Website</b><a href="{SITE}">nongnapatlab.github.io</a></li>
        <li><b>GitHub</b><a href="https://github.com/Nongnapatlab">github.com/Nongnapatlab</a></li>
      </ul>
    </div>
    <div class="photo">
      <div class="photo__img"><img src="../assets/photo.jpg" alt="Nongnapat Sunontanam"></div>
      <div class="badge">OPEN TO<br>INTERN-<br>SHIP</div>
      <span class="sticker sticker--a">Python</span>
      <span class="sticker sticker--b">ML · LLM</span>
    </div>
  </div>

  <div class="edu">
    <div><h3>B.Sc. Data Science and Innovation</h3><p>Thammasat University · Aug 2023 – present</p></div>
    <b>Expected 2027</b>
  </div>
  <div class="band">
    <div class="coral"><b>8</b><span>projects in this portfolio</span></div>
    <div class="yellow"><b>2</b><span>live demos you can open</span></div>
    <div class="mint"><b>1</b><span>published paper · AJCC 2026</span></div>
    <div class="lilac"><b>Top 10</b><span>Thai lexicon hackathon</span></div>
  </div>

  <div>
    <p class="eyebrow" style="margin-bottom:2mm">Contents</p>
    <div class="toc">
      <a href="#experience"><i>★</i><span><strong>Experience</strong><small>EGAT internship · Sports Club · CIS</small></span><em>p. 2</em></a>
      <a href="#awards"><i>✦</i><span><strong>Publication, awards &amp; skills</strong><small>AJCC 2026 · hackathons · tools</small></span><em>p. 3</em></a>
      {toc}
    </div>
  </div>
  {foot(1, total)}
</section>"""


def experience_page(total):
    w, t, o, d, tags = EXPERIENCE[0]
    nums = "".join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in [
        ("6 days", "forecast horizon"), ("30 min", "resolution"), ("5", "regions"), ("−1,527 → +17", "MW error at 8 PM, after the fix")])
    steps = "".join(f'<div class="step {c}"><b>{h}</b><span>{x}</span></div>' for c, h, x in [
        ("tint", "Load history", "30-min data, 5 regions"),
        ("blue", "3 models", "XGBoost · LightGBM · LSTM"),
        ("yellow", "Optuna", "tunes each model"),
        ("coral", "Ensemble", "6-day forecast, 5 regions"),
        ("mint", "Docker + cron", "daily run, backfill, watchdog"),
    ])
    others = "".join(
        f'<div class="xcard"><span class="job__when">{e(w2)}</span><h3>{e(t2)}</h3><p class="org">{e(o2)}</p><p>{e(d2)}</p>'
        + (f'<div class="tags">{"".join(f"<span>{e(x)}</span>" for x in tg)}</div>' if tg else "")
        + "</div>"
        for w2, t2, o2, d2, tg in EXPERIENCE[1:]
    )
    return f"""
<section class="page" id="experience">
  <div><p class="eyebrow">Work &amp; activities</p><h2 class="h2" style="font-size:30pt;margin-top:1.5mm">Experience</h2></div>
  <article class="egat">
    <div>
      <div class="meta"><span>{e(w)}</span><span>Internship</span></div>
      <h3>{e(t)}</h3>
      <p class="org">{e(o)}</p>
      <p>{e(d)}</p>
    </div>
    <div class="nums">{nums}</div>
    <div>
    <p class="eyebrow" style="margin:0 0 2.5mm">How the forecast job works</p>
    <div class="flow">{steps}</div>
    <div class="tags" style="margin-top:4.5mm">{"".join(f"<span>{e(x)}</span>" for x in tags + ["XGBoost", "LightGBM", "LSTM", "cron"])}</div>
    <p class="note">Concept only — EGAT's data, code and screens are confidential and not shown here.</p>
    </div>
  </article>
  <div class="xrow">{others}</div>
  {foot(2, total)}
</section>"""


def awards_page(total):
    awards = "".join(f'<div class="award {c}"><span>{y}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for c, y, t, d in AWARDS)
    skills = "".join(f'<div><h3>{e(h)}</h3><div class="tags">{"".join(f"<span>{e(x)}</span>" for x in xs)}</div></div>' for h, xs in SKILLS)
    return f"""
<section class="page" id="awards">
  <div><p class="eyebrow">Recognition</p><h2 class="h2" style="font-size:30pt;margin-top:1.5mm">Publication <em>&amp;</em> awards</h2></div>
  <div class="awards awards--big">{awards}</div>
  <div><p class="eyebrow">Tools</p><h2 class="h2" style="font-size:30pt;margin-top:1.5mm">Things I <em>use</em></h2></div>
  <div class="skills skills--big">{skills}</div>
  {foot(3, total)}
</section>"""


def project_page(i, p, total):
    picks = PICKS[p["slug"]]
    cap = captions(p)
    base = f"../assets/work/{p['slug']}"
    live = any(label.lower().startswith("live") for label, _ in p["links"])
    meta = f'<span>{e(p["year"])}</span><span>{e(p["kind"])}</span>' + ('<span class="live">Live demo</span>' if live else "")
    role = f'<p class="role">Role — {e(p["role"])}</p>' if p["role"] else ""
    stats = "".join(f"<li><b>{e(v)}</b><span>{e(k)}</span></li>" for v, k in p["stats"])
    secs = "".join(f"<div><h2>{e(h)}</h2><p>{e(t)}</p></div>" for h, t in p["sections"])
    gal = "".join(
        f'<figure><div class="shot"><img src="{base}/{f}" alt=""></div><figcaption>{e(cap.get(f, ""))}</figcaption></figure>' for f in picks
    )
    tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"])
    links = "".join(f'<a href="{e(url(p["slug"], h))}">{e(label)} ↗</a>' for label, h in p["links"])
    links += f'<a href="{SITE}/projects/{p["slug"]}.html">All slides ↗</a>'
    return f"""
<section class="page" id="{p['slug']}">
  <header class="p-head {p['color']}">
    <span class="p-num">{i + 1:02d}</span>
    <div class="meta">{meta}</div>
    <h1>{e(p['title'])}</h1>
    <p>{e(p['summary'])}</p>
    {role}
  </header>
  <ul class="p-stats">{stats}</ul>
  <div class="p-secs" style="grid-template-columns: repeat({len(p['sections'])}, 1fr)">{secs}</div>
  <div class="p-gal">{gal}</div>
  <div class="p-bottom"><div class="tags">{tags}</div><div class="links">{links}</div></div>
  {foot(i + 4, total)}
</section>"""


def main():
    for p in PROJECTS:
        missing = [f for f in PICKS[p["slug"]] if not (ROOT / "assets/work" / p["slug"] / f).exists()]
        if missing:
            raise SystemExit(f"{p['slug']}: missing {missing}")
    total = len(PROJECTS) + 3
    pages = [cover_page(total), experience_page(total), awards_page(total)] + [project_page(i, p, total) for i, p in enumerate(PROJECTS)]
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nongnapat Sunontanam · Portfolio</title>
  <meta name="robots" content="noindex">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&family=Inter:wght@400;500;600&family=IBM+Plex+Sans+Thai:wght@400;600&display=swap" rel="stylesheet">
  <style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    out = ROOT / "print"
    out.mkdir(exist_ok=True)
    (out / "portfolio.html").write_text(html, encoding="utf-8")
    print("wrote print/portfolio.html")


if __name__ == "__main__":
    main()
