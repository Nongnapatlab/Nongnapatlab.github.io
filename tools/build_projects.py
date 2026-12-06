"""Generate projects/<slug>.html from the PROJECTS list below.

Run from the repo root:  python3 tools/build_projects.py
Images live in assets/work/<slug>/ ; edit text here, then rebuild.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PROJECTS = [
    {
        "slug": "ncds",
        "title": "NCDs Care Connect",
        "color": "coral",
        "year": "2025–2026",
        "kind": "Senior project",
        "role": "System architect & developer",
        "cover": "s-01.jpg",
        "summary": "A LINE chatbot that reads a photo of a lab result slip, explains the numbers in plain Thai, and screens for five non-communicable diseases.",
        "stats": [("8.3% → 100%", "OCR accuracy on 40 mock slips"), ("261", "automated tests"), ("5", "NCDs screened")],
        "tags": ["Flask", "SQLite", "Typhoon OCR / LLM", "RAG (BM25)", "LINE Messaging API"],
        "sections": [
            ("Problem", "Many people get an annual check-up but can't read their own lab results. “FBS 130 mg/dL” means nothing unless someone explains it, so early warning signs get ignored."),
            ("What I built", "Users send a photo of their slip to a LINE OA. Typhoon OCR pulls out the values, a rule engine based on Thai clinical guidelines decides the risk level, and an LLM writes the explanation using only facts retrieved from a small medical knowledge base (BM25). I designed the architecture and wrote most of the backend and tests."),
            ("Results", "OCR field accuracy went from 8.3% to 100% on 40 simulated slips. The rule engine matched all 47 test cases. All testing used simulated data — no real patient records."),
        ],
        "links": [("Slides (PDF)", "ncds-care-connect-slides.pdf")],
        "galleries": [
            ("Presentation", [
                ("s-01.jpg", "Title"), ("s-02.jpg", "How the system works"), ("s-03.jpg", "Data preparation pipeline"),
                ("s-04.jpg", "Screening criteria for each disease"), ("s-05.jpg", "Analysis and simulated data"),
                ("s-06.jpg", "OCR example on a mock lab slip"), ("s-07.jpg", "Design principles"),
                ("s-08.jpg", "What the user sees"), ("s-09.jpg", "Chatbot screens"), ("s-10.jpg", "EDA"),
                ("s-11.jpg", "9-week plan"),
            ]),
        ],
    },
    {
        "slug": "next-stop",
        "title": "Next Stop",
        "color": "yellow",
        "year": "2026",
        "kind": "Individual",
        "role": "Everything — data, backend, frontend",
        "cover": "a-01.jpg",
        "summary": "A Bangkok rail helper built on a graph database: find a route, pick a fair meeting point for a group, see how far you can go in 30 minutes, or ask the AI chat.",
        "stats": [("190+", "stations across 10 lines"), ("460", "station exits"), ("560", "nearby places")],
        "tags": ["Neo4j", "Cypher", "Gemini", "Leaflet", "Docker", "Nginx"],
        "sections": [
            ("Problem", "Bangkok has many rail lines run by different operators. Most apps show a route, but not which exit to take, where a group should meet, or how far you can get in a set time."),
            ("What I built", "I modelled stations, lines, exits and places as a graph in Neo4j, so questions like “shortest route with fewest transfers” or “a station fair for three people” become graph queries. The web app uses Leaflet for the map and Gemini for a chat that answers using the graph."),
            ("Features", "Route search · group meeting point · reachable-in-X-minutes map · full network view · AI chat · Thai/English · mobile layout."),
        ],
        "links": [("Live demo", "https://nextstop-ney.netlify.app"), ("Graph report (PDF)", "next-stop-report.pdf")],
        "galleries": [
            ("App", [
                ("a-01.jpg", "Route search"), ("a-02.jpg", "Meeting point for a group"),
                ("a-03.jpg", "Where can I go in 30 minutes?"), ("a-04.jpg", "Network overview"),
                ("a-05.jpg", "AI chat"), ("m-01.jpg", "Mobile layout"),
            ]),
        ],
    },
    {
        "slug": "million-hair",
        "title": "Million Hair Studio",
        "color": "lilac",
        "year": "2026",
        "kind": "DX course project · Team of 2",
        "role": "",
        "cover": "s-01.jpg",
        "summary": "A LINE booking system for a hair salon: customers book in five steps inside LINE, and the shop gets a back office with stylist schedules, payment-slip checks and reports. The salon is fictional and the business numbers are case-study assumptions.",
        "stats": [("24/7", "self-service booking in LINE"), ("5 steps", "service → stylist → time → details → deposit"), ("120 days", "simulated data for the analytics tab")],
        "tags": ["LINE LIFF", "Google Apps Script", "Google Sheets", "Flex Message", "PromptPay QR"],
        "sections": [
            ("Problem", "The salon took bookings by chat and phone and wrote them in a notebook — no deposit, no reminders. About 10% of customers didn't show up, and the admin spent around 8 minutes on each booking."),
            ("What we built", "A LIFF app where customers pick a service, stylist and time, pay a deposit by PromptPay QR, and manage their own appointments. The back office shows each stylist's schedule, checks slips, adds walk-ins and exports reports. Everything runs on Google Apps Script and Sheets, so there's no server cost."),
            ("Data part", "From 120 days of simulated bookings, the analytics tab estimates real service times and no-show risk, then suggests booking slot lengths and deposit sizes. Pressing “apply” updates the booking system right away."),
        ],
        "links": [("Live demo", "https://nongnapatlab.github.io/million-hair-queue/"), ("Case study (PDF)", "million-hair-case-study.pdf")],
        "galleries": [
            ("Case study", [
                ("s-01.jpg", "Title"), ("s-02.jpg", "The salon"), ("s-03.jpg", "How it worked before"),
                ("s-04.jpg", "Cost of no-shows"), ("s-06.jpg", "Goals and KPIs"), ("s-08.jpg", "From “Book now” to the shop report"),
                ("s-09.jpg", "Three layers, all free tools"), ("s-10.jpg", "How the pieces connect"),
                ("s-11.jpg", "Booking in 5 steps"), ("s-12.jpg", "Lookbook before booking"), ("s-13.jpg", "New smart features"),
                ("s-14.jpg", "Learning real service times from data"), ("s-15.jpg", "Deposit by customer risk"),
                ("s-17.jpg", "Revenue and monthly cost"), ("s-19.jpg", "Payback estimate"), ("s-21.jpg", "Roadmap"), ("s-24.jpg", "Summary"),
            ]),
            ("Brand & LINE", [
                ("i-01.jpg", "Poster with “Book on LINE” QR"), ("i-02.jpg", "LINE OA screens"), ("i-03.jpg", "Rich menu"),
            ]),
        ],
    },
    {
        "slug": "one-tu",
        "title": "ONE DATA for ONE TU",
        "color": "lilac",
        "year": "2024–2026",
        "kind": "University project · In progress",
        "role": "Starter kit & integration",
        "cover": "k-01.jpg",
        "summary": "One data dashboard for Thammasat University. The 2024 phase was a Looker Studio dashboard. Since 2026 I have been building a starter kit so five domain teams can publish dashboards that look and work the same, then merging them into one website.",
        "stats": [("5", "domain teams on one kit"), ("100", "charts across 3 merged domains"), ("10+", "KPIs in the 2024 dashboard")],
        "tags": ["Python", "JavaScript", "JSON config", "Vercel", "Looker Studio", "Data dictionary"],
        "sections": [
            ("Problem", "University data sat in different offices and formats, so the same KPI could come out differently depending on who calculated it."),
            ("2024 — first dashboard", "We gathered award and survey data, defined each KPI in a shared data dictionary, and built a Looker Studio dashboard: 10+ KPIs, 1,042 award records and 2,109 survey responses, plus a guide on how to read each chart."),
            ("2026 — now: one kit for every team", "Each domain team used to build its own page, so pages looked and behaved differently. I wrote a starter kit: shared dashboard code and styles, one JSON config per domain, scripts that check the data and config, a step-by-step manual, and an AI prompt that helps turn Excel files into JSON. Teams only write data and config, no web code."),
            ("How it comes together", "A merge script unpacks each team's zip, upgrades old kit files, runs every check and builds one site with a landing page. Every chart is labelled as real or simulated data. The site is shared only inside the project while the real data is reviewed."),
        ],
        "links": [("Dashboard slides (PDF)", "one-tu-dashboard.pdf"), ("User guide & KPI dictionary (PDF)", "one-tu-user-guide.pdf")],
        "galleries": [
            ("2026 — starter kit (simulated data)", [
                ("k-01.jpg", "Topic picker and dashboard built from the kit"),
            ]),
            ("2024 — Looker Studio dashboard", [
                ("s-01.jpg", "Title"), ("s-02.jpg", "Project overview"), ("s-03.jpg", "Landing page"),
                ("s-04.jpg", "Awards dashboard"), ("s-05.jpg", "Student satisfaction dashboard"),
                ("s-06.jpg", "KPI — student satisfaction"), ("s-08.jpg", "KPI — graduate attributes"),
                ("s-09.jpg", "KPI — student awards"), ("s-13.jpg", "KPI — staff publications"),
                ("s-16.jpg", "KPI — academic"), ("s-19.jpg", "KPI — enrolment"),
            ]),
            ("User guide", [
                ("g-01.jpg", "Cover"), ("g-05.jpg", "Access channels"), ("g-06.jpg", "Dashboard layout"), ("g-09.jpg", "KPI dictionary page"),
            ]),
        ],
    },
    {
        "slug": "dropout",
        "title": "Student Dropout Prediction",
        "color": "blue",
        "year": "2025",
        "kind": "Team of 4 · Published",
        "role": "Project lead & UX/UI",
        "cover": "s-01.jpg",
        "summary": "An early-warning system that flags students at risk of dropping out, with separate views for students and teachers.",
        "stats": [("0.65–0.93", "F1 on the at-risk group (XGBoost)"), ("20,919", "student records"), ("AJCC 2026", "presented in Sapporo")],
        "tags": ["XGBoost", "Random Forest", "Logistic Regression", "FastAPI", "Docker", "UX/UI"],
        "sections": [
            ("Problem", "By the time a student is officially at risk, it's often too late to help. Advisors need a signal earlier — ideally from data the university already has."),
            ("What I did", "I led the team, planned the work, checked the modelling for leakage and mistakes, and designed the dashboard. Teammates built the models. We trained separate models by term (Term 1, 2, 3+) so the system only uses data available at that point."),
            ("Results", "XGBoost reached F1 0.65–0.93 on the at-risk group depending on the term. The work was published in Asian Health, Science and Technology Reports 34(4), 4692 and presented at AJCC 2026. Names in the screenshots are mock data."),
        ],
        "links": [("Slides (PDF)", "dropout-prediction-slides.pdf")],
        "galleries": [
            ("Presentation", [
                ("s-01.jpg", "Title"), ("s-03.jpg", "Pain points"), ("s-04.jpg", "Proposed solution"),
                ("s-06.jpg", "Workflow"), ("s-07.jpg", "Data source and overview"), ("s-10.jpg", "Models compared"),
                ("s-12.jpg", "Modelling by term — no data leakage"), ("s-13.jpg", "Feature engineering"),
                ("s-17.jpg", "Model comparison"),
            ]),
            ("Dashboard & API", [
                ("s-19.jpg", "Student input form"), ("s-20.jpg", "Individual risk report"),
                ("s-22.jpg", "Teacher portal"), ("s-23.jpg", "Risk list (mock data)"),
                ("s-24.jpg", "Student detail popup"), ("s-26.jpg", "FastAPI endpoints"), ("s-27.jpg", "Running in Docker"),
            ]),
        ],
    },
    {
        "slug": "thailexkg",
        "title": "ThaiLexKG",
        "color": "mint",
        "year": "2026",
        "kind": "Hackathon · Top 10",
        "role": "",
        "cover": "s-01.jpg",
        "summary": "Joining three Thai dictionaries into one knowledge graph so an LLM can answer word-meaning questions with sources, using GraphRAG. Top 10 at the “เปิดคลังคำ พลิกคลังคิด” Hackathon.",
        "stats": [("95%", "source fidelity"), ("90%", "multi-hop QA accuracy"), ("92%", "node & edge coverage")],
        "tags": ["Knowledge graph", "GraphRAG", "LLM", "Thai NLP"],
        "sections": [
            ("Problem", "LEXITRON, Thai WordNet and Thai Wiktionary each hold part of the picture, in different formats. Vector RAG over raw text mixes up word senses and can't show where an answer came from."),
            ("Approach", "Harmonise the three sources, extract relations (synonyms, hypernyms, senses), and store them as a lexical graph. Answers are built by walking the graph, so each one cites the entries it used."),
            ("Results", "On our ThaiLexQA benchmark: 95% source fidelity, 92% node & edge coverage and 90% multi-hop QA accuracy, compared head-to-head with a vector-only RAG."),
        ],
        "links": [("Pitch deck (PDF)", "thailexkg-slides.pdf")],
        "galleries": [
            ("Pitch deck", [
                ("s-01.jpg", "From single dictionaries to a language graph"), ("s-02.jpg", "Thai language data today"),
                ("s-03.jpg", "Why vector RAG struggles"), ("s-04.jpg", "Building the lexical graph"),
                ("s-05.jpg", "End-to-end pipeline"), ("s-06.jpg", "Vector RAG vs GraphRAG"),
                ("s-07.jpg", "Multi-hop reasoning example"), ("s-08.jpg", "Head-to-head demo"),
                ("s-09.jpg", "Answers grounded in references"), ("s-10.jpg", "ThaiLexQA results"), ("s-11.jpg", "Roadmap"),
            ]),
        ],
    },
    {
        "slug": "thai-asr",
        "title": "Thai Speech Recognition",
        "color": "pink",
        "year": "2026",
        "kind": "Course project · Kaggle",
        "role": "Individual",
        "cover": "s-01.jpg",
        "summary": "Transcribing Thai speech with two Thai-tuned Whisper models plus simple cleanup rules. Dev WER dropped from 25.88% to 9.99%.",
        "stats": [("25.88 → 9.99", "dev WER (%)"), ("0.27 → 0.16", "Kaggle public score"), ("186/186", "test files, reproducible")],
        "tags": ["Whisper", "PyThaiNLP", "LoRA", "Ensembling"],
        "sections": [
            ("Approach", "Started from the team baseline (Whisper large-v3, zero-shot) and went through its errors file by file. Switched to two models already tuned for Thai (Thonburian, Pathumma), tuned decoding, added rules for repeated phrases and numbers, then picked the shorter of the two transcripts."),
            ("Rules I kept", "Every choice was made on the 240-file dev set only; the test set was only transcribed. No manual edits to outputs."),
            ("What didn't work", "Two rounds of LoRA fine-tuning made results worse, so I dropped them and wrote a fuzzy de-loop rule instead."),
        ],
        "links": [("Slides (PDF)", "thai-asr-slides.pdf")],
        "galleries": [
            ("Presentation", [
                ("s-01.jpg", "Title"), ("s-02.jpg", "Roadmap and scores at each step"), ("s-03.jpg", "How Whisper works"),
                ("s-04.jpg", "My approach"), ("s-05.jpg", "Pipeline"), ("s-06.jpg", "Rules and ensemble"),
                ("s-07.jpg", "What changed the score"), ("s-08.jpg", "Results"), ("s-09.jpg", "Error analysis"), ("s-10.jpg", "What I learned"),
            ]),
        ],
    },
    {
        "slug": "olist",
        "title": "Olist Retail Dashboard",
        "color": "blue",
        "year": "2025",
        "kind": "Course project · Team of 4",
        "role": "",
        "cover": "s-01.jpg",
        "summary": "A Looker Studio dashboard on the Olist Brazilian e-commerce dataset: sales trends, high-value customers (RFM), cohort retention and product pairs for cross-selling.",
        "stats": [("4", "dashboard pages"), ("RFM", "customer segments"), ("Cohort", "retention analysis")],
        "tags": ["Python", "Colab", "Looker Studio", "RFM", "Market basket"],
        "sections": [
            ("Goal", "Turn Olist's raw tables into a dashboard a manager could use to see sales, find valuable customers, and spot cross-sell opportunities."),
            ("Workflow", "Joined orders, items, customers, payments and reviews → cleaned in Python on Colab → built summary tables for RFM, cohorts and market basket → exported to Looker Studio."),
        ],
        "links": [("Slides (PDF)", "olist-dashboard-slides.pdf")],
        "galleries": [
            ("Presentation", [
                ("s-01.jpg", "Title"), ("s-03.jpg", "Agenda"), ("s-04.jpg", "Background and objectives"),
                ("s-05.jpg", "Data and workflow"), ("s-07.jpg", "Overview page"), ("s-08.jpg", "Monthly sales trend"),
                ("s-09.jpg", "Payment mix"), ("s-10.jpg", "Sales by state"), ("s-11.jpg", "Top categories and cities"),
                ("s-12.jpg", "RFM page"), ("s-13.jpg", "Recency distribution"), ("s-16.jpg", "Revenue by RFM segment"),
            ]),
        ],
    },
]

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Nongnapat Sunontanam</title>
  <meta name="description" content="{summary}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&family=Inter:wght@400;500;600&family=IBM+Plex+Sans+Thai:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../style.css">
  <script>
    try {{ const t = localStorage.getItem('theme'); if (t) document.documentElement.dataset.theme = t; }} catch (e) {{}}
  </script>
</head>
<body class="is-ready page-project">
  <div class="cursor" aria-hidden="true"></div>

  <header class="nav">
    <a href="../index.html" class="nav__logo">nongnapat<span>.</span></a>
    <nav class="nav__links" aria-label="Main">
      <a href="../index.html#work">Work</a>
      <a href="../index.html#experience">Experience</a>
      <a href="../index.html#skills">Skills</a>
      <a href="../index.html#contact">Contact</a>
    </nav>
    <button class="theme-toggle" aria-label="Toggle dark mode">
      <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path class="sun" d="M12 4V2m0 20v-2m8-8h2M2 12h2m13.66-5.66 1.41-1.41M4.93 19.07l1.41-1.41m0-11.32L4.93 4.93m14.14 14.14-1.41-1.41M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Z"/><path class="moon" d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
    </button>
  </header>

  <main>
    <section class="p-hero">
      <a href="../index.html#work" class="p-back">← All work</a>
      <div class="project__meta p-meta reveal"><span>{year}</span><span>{kind}</span></div>
      <h1 class="p-title reveal">{title}</h1>
      <p class="p-summary reveal">{summary}</p>
      {role_html}
      <div class="p-links reveal">{links_html}</div>
    </section>

    <figure class="p-cover p-cover--{color} reveal">
      <button class="zoom" data-src="{base}/{cover}" data-caption="{title}" aria-label="Enlarge cover image">
        <img src="{base}/{cover}" alt="{title} cover" loading="eager">
      </button>
    </figure>

    <section class="p-body">
      <ul class="p-stats reveal">{stats_html}</ul>
      <div class="p-sections">{sections_html}</div>
      <div class="tags p-tags reveal">{tags_html}</div>
    </section>

    {galleries_html}

    <nav class="p-next" aria-label="Next project">
      <a href="{next_slug}.html" class="p-next__link magnetic">
        <span>Next project</span>
        <b>{next_title} →</b>
      </a>
    </nav>
  </main>

  <footer class="footer">
    <span>© 2026 Nongnapat Sunontanam</span>
    <a href="../index.html">Back to home ↑</a>
  </footer>

  <div class="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
    <button class="lightbox__close" aria-label="Close">✕</button>
    <button class="lightbox__nav lightbox__prev" aria-label="Previous image">←</button>
    <figure class="lightbox__fig"><img alt=""><figcaption></figcaption></figure>
    <button class="lightbox__nav lightbox__next" aria-label="Next image">→</button>
  </div>

  <script src="../i18n.js"></script>
  <script src="../script.js"></script>
</body>
</html>
"""


def build(p, nxt):
    e = escape
    base = f"../assets/work/{p['slug']}"
    links = "".join(
        f'<a href="{href if href.startswith("http") else f"{base}/{href}"}" class="btn {"btn--dark" if i == 0 else "btn--ghost"} magnetic" target="_blank" rel="noopener">{e(label)} ↗</a>'
        for i, (label, href) in enumerate(p["links"])
    )
    stats = "".join(f"<li><b>{e(v)}</b><span>{e(k)}</span></li>" for v, k in p["stats"])
    sections = "".join(f'<div class="p-section reveal"><h2>{e(h)}</h2><p>{e(t)}</p></div>' for h, t in p["sections"])
    tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"])
    galleries = []
    for gi, (name, items) in enumerate(p["galleries"]):
        cells = "".join(
            f'<li class="reveal"><button class="zoom" data-src="{base}/{f}" data-caption="{e(c)}" aria-label="Enlarge: {e(c)}">'
            f'<img src="{base}/{f}" alt="{e(c)}" loading="lazy"></button><span>{e(c)}</span></li>'
            for f, c in items
        )
        galleries.append(
            f'<section class="p-gallery"><div class="p-gallery__head"><h2 class="reveal">{e(name)}</h2>'
            f'<span class="reveal">{len(items)} images · click to enlarge</span></div><ul class="gallery">{cells}</ul></section>'
        )
    role_html = f'<p class="p-role reveal">Role — {e(p["role"])}</p>' if p["role"] else ""
    return PAGE.format(
        title=e(p["title"]), summary=e(p["summary"]), year=e(p["year"]), kind=e(p["kind"]),
        role_html=role_html, links_html=links, color=p["color"], base=base, cover=p["cover"],
        stats_html=stats, sections_html=sections, tags_html=tags, galleries_html="\n    ".join(galleries),
        next_slug=nxt["slug"], next_title=e(nxt["title"]),
    )


if __name__ == "__main__":
    out = ROOT / "projects"
    out.mkdir(exist_ok=True)
    for i, p in enumerate(PROJECTS):
        missing = [f for _, items in p["galleries"] for f, _ in items if not (ROOT / "assets/work" / p["slug"] / f).exists()]
        if missing:
            raise SystemExit(f"{p['slug']}: missing {missing}")
        (out / f"{p['slug']}.html").write_text(build(p, PROJECTS[(i + 1) % len(PROJECTS)]), encoding="utf-8")
        print("wrote", f"projects/{p['slug']}.html")
