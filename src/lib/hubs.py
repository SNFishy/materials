"""Hub pages (Home, Chapters, Trainers, Look Up, 3D Models, Explore, Progress) and the shared tool pages,
laid out exactly as OrgChem's: site bar, crumbs, subnav, title, lede, about, scripts, page foot."""
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, cards, join
from registry import TRAINERS, GROUPS

SUB = {
    "Trainers": [("Trainers", "Overview"), ("Question Drill", "Question Drill"), ("Spaced Review", "Spaced Review"), ("Mock Exams", "Mock Exams"), ("Build the Derivation", "Derivations"), ("Redo Mistakes", "Redo Mistakes"),
                 ("Daily 10", "Daily 10"), ("Question Bank", "Questions"), ("Chapter Questions", "Chapter Qs"), ("Flashcard Flip", "Flip")],
    "Labs": [("Labs", "Overview"), ("Phase Diagram Lab", "Phase diagrams"), ("Tensile Tester", "Tensile tester"), ("Unit Cell Viewer", "Unit cells"), ("Materials Chart", "Materials chart")],
    "Exam Prep": [("Exam Prep", "Overview"), ("Practice Papers", "Practice Papers"), ("Mini Papers", "Mini Papers"), ("Revision Planner", "Planner"), ("Spec Checklist", "Spec"), ("Mistake Log", "Mistake Log")],
    "Progress": [("Progress", "Overview"), ("All-Time Stats", "All Time"), ("Progress Report", "This Week"), ("Quests and Records", "Quests"), ("Badges", "Badges"), ("Weak Spots", "Weak Spots")],
    "Look Up": [("Look Up", "Overview"), ("Formula Book", "Formula Book"), ("Materials Data", "Materials Data"), ("Spec Checklist", "Spec"), ("All Equations", "Formulae"), ("All Definitions", "Definitions"), ("Free Books", "Free Books")],
    "Explore": [("Explore", "Overview"), ("Chapter Mind Maps", "Mind Maps"), ("Course Map", "Course Map"), ("Study Ambience", "Ambience")],
    "Chapters": [("Chapters", "All"), ("A-level Chapters", "A-level"), ("Year 1 Chapters", "Year 1"), ("Year 2 Chapters", "Year 2"), ("Year 3 Chapters", "Year 3"), ("All Definitions", "Definitions"), ("All Equations", "Formulae"), ("Derivation Index", "Derivations")],
}
LABS = [
    ("phase", "Phase Diagram Lab", "chart", 12, 6, "📈", "Cu–Ni, Pb–Sn and Fe–C with tie lines", "Move a point around three real phase diagrams. The tie line, the lever rule and a sketch of the microstructure follow it.",
     "Drag the point, or use the sliders. In a two-phase region the coloured dots mark the two compositions and the bar lengths show the lever rule: each phase's share is the arm on the **other** side. **Cool slowly** drops the temperature so you can watch the structure form. The diagrams are simplified for learning (δ-iron is left out), so read exact values from a published diagram. Theory: chapters [[12 Simple Notes|12]] and [[17 Simple Notes|17]]."),
    ("tensile", "Tensile Tester", "wave", 3, 6, "🧲", "Pull ten materials until they break", "Load a sample, unload it, neck it and break it, with engineering and true stress side by side.",
     "Press **Pull**, or drag the strain slider and stop anywhere. **Unload** shows the permanent strain that is left. **Zoom on small strains** makes the elastic part visible. Tick **Keep curves to compare** to stack materials. The curves are models built from typical values, not test data. Theory: chapters [[03 Simple Notes|3]], [[11 Simple Notes|11]] and [[13 Simple Notes|13]]."),
    ("cell", "Unit Cell Viewer", "cube", 7, 6, "🧊", "Nine crystal structures in 3D", "Turn a crystal in three dimensions, grow the atoms until they touch, and cut it with any plane.",
     "Drag to turn. Slide **Atom size** to the end to see atoms touch along the close-packed direction. For cubic crystals type Miller indices to show the plane, its spacing and whether X-rays see it. For negative indices the origin moves to another corner, as you would do on paper. Theory: chapters [[07 Simple Notes|7]] and [[08 Simple Notes|8]]."),
    ("chart", "Materials Chart", "dice", 6, 5, "🗺️", "Rank 47 materials for a job", "Plot any two properties of 47 materials, pick a job, and see which materials win.",
     "Choose a **Job** and the chart ranks every material by the right performance index. The dashed line joins materials that score the same; those on its better side beat it. Hide families with the buttons, or set a minimum toughness to rule out brittle ones. Values are typical, for learning only: see [[Materials Data]]. Theory: chapter [[06 Simple Notes|6]]."),
]
HUB_LABEL = {"Labs": "Labs", "Trainers": "Trainers", "Exam Prep": "Exams", "Progress": "Progress", "Look Up": "Look Up", "Explore": "Explore", "Chapters": "Chapters"}


FREE_BOOKS = """These are free and legal to read online. Chapters name the sections that match in a **Read alongside** line. The notes and questions here are written in our own words; nothing is copied from these sources.

## Long books (750 pages or more)
| Book | Pages | Useful for |
|---|---|---|
| [Averill & Eldredge, *General Chemistry*](https://open.umn.edu/opentextbooks/textbooks/general-chemistry-principles-patterns-and-applications) | 2,365 | bonding, crystals, polymers: chapters 4, 5, 7–9, 13, 14, 26 |
| [MIL-HDBK-5J, *Metallic Materials*](https://everyspec.com/MIL-HDBK/MIL-HDBK-0001-0099/MIL_HDBK_5J_139/) | 1,733 | alloy data: chapters 6, 18 (cancelled document: for study, not design) |
| [OpenStax, *Chemistry 2e*](https://openstax.org/books/chemistry-2e/pages/preface) | 1,329 | bonding, solids and polymers: chapters 4, 5, 7 |
| [*USAF Damage Tolerant Design Handbook*, Rev B](https://archive.org/details/DTIC_ADA153161) | 1,333 | fracture and fatigue: chapters 19, 20, 23, 27 |
| [*Aerospace Structural Metals Handbook*, vol. 1](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD737970.xhtml) | 782 | alloy data: chapters 17, 18 |
| [Bower, *Applied Mechanics of Solids*](https://solidmechanics.org/) | 774 | plasticity, viscoelasticity, fracture: chapters 22–24 |
| [*Damage Tolerant Design Handbook*, data vol. 4](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA141902.xhtml) | 770 | crack-growth data: chapters 20, 23 |

## Courses, shorter books and databases
| Source | Useful for |
|---|---|
| [Roylance, *Mechanics of Materials* modules, MIT 3.11](https://web.mit.edu/course/3/3.11/www/module_list.html) | chapters 2, 3, 11, 14, 19, 20, 23–25 |
| [MIT 3.091 *Introduction to Solid-State Chemistry*](https://ocw.mit.edu/3-091F18) | videos and problems for chapters 4, 7–10, 13, 14 |
| [DoITPoMS, University of Cambridge](https://doitpoms.ac.uk) | interactive lessons and micrographs for most university chapters |
| [Bhadeshia's teaching pages](https://brearley.msm.cam.ac.uk/teaching.html) | steels, crystallography and transformations: chapters 8, 16, 17 |
| [US DOE *Material Science* handbook](https://www.energy.gov/node/4857922) | clear basics: chapters 1–3, 7, 9, 21 |
| [OpenStax, *College Physics 2e*](https://openstax.org/books/college-physics-2e/pages/preface) | elasticity and density: chapters 1, 2 |
| [Crystallography Open Database](https://www.crystallography.net/cod) | real crystal structures |
| [Materials Project](https://legacy.materialsproject.org/terms) | computed properties of compounds |"""


def tool_page(title, hub, lede_txt, scripts, about_txt=None, extra_css=("oc-tool",), tags=("oc/study-tools",), sub=None, body_after=""):
    sub_items = SUB.get(sub or hub)
    label_for = dict(sub_items).get(title) if sub_items else None
    return join(
        fm(["oc-wide"] + list(extra_css) + ["oc-site"], list(tags)),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label_for or "") if sub_items else "",
        f"# {title}",
        lede(lede_txt),
        about(about_txt) if about_txt else "",
        *scripts,
        body_after,
        pagefoot([(hub, f"← Back to {HUB_LABEL.get(hub, hub)}"), ("00 Home", "⌂ Home")]))


def hub_page(name, lede_txt, blocks, css=("oc-hub",)):
    sub_items = SUB.get(name)
    return join(
        fm(["oc-wide", "oc-site"] + list(css), ["oc/hub"]),
        site(name),
        back([["00 Home", "⌂ Home"], [None, name]]),
        subnav(sub_items, sub_items[0][1]) if sub_items else "",
        f"# {name}",
        lede(lede_txt),
        *blocks,
        pagefoot([("00 Home", "⌂ Home")]))


def hub_page_tab(hub, label, title, lede_txt, blocks):
    sub_items = SUB.get(hub)
    return join(
        fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label),
        f"# {title}",
        lede(lede_txt),
        *blocks,
        pagefoot([(hub, f"← All chapters"), ("00 Home", "⌂ Home")]))


def trainer_cards(group):
    return cards([[t[1], t[2], t[3]] for t in TRAINERS if t[4] == group])


def pages(S):
    """S: stats dict. Returns {path: markdown}."""
    out = {}
    nch = S["chapters"]
    out["00 Home.md"] = join(
        fm(["oc-dash", "oc-site", "oc-home"], ["oc/home"]),
        site(None),
        dv("decks", raw="{silent: true}"), dv("zhome"),
        "## Exam countdown and weak spots\n" + dv("countdown"),
        "## Everything in Materials\n" + cards([["Chapters", "📚", f"{nch} chapters, A-level to Year 3"], ["Trainers", "🎯", f"{len(TRAINERS)} trainers, plus 40 in every chapter"], ["Labs", "🧪", "Phase diagrams, tensile tester, unit cells, chart"], ["Exam Prep", "📝", f"{S['papers']} papers, {S['minis']} mini papers"],
                                ["Look Up", "🔎", "Formula book, materials data, spec"], ["Explore", "🧭", "Mind maps and the course map"], ["Progress", "🏆", "Level, badges, quests"]]))
    out["Chapters.md"] = hub_page("Chapters", f"All {nch} chapters, from A-level to the third year of a university materials degree. Open one to read its notes, work through its derivations and test yourself.", [
        dv("chapters", {"parts": S["parts"]}),
        "## Across all chapters\n" + cards([["All Definitions", "📖", f"{S['defs']:,} definitions"], ["All Equations", "🧮", f"{S['eqns']} formulae"], ["Derivation Index", "✍️", f"{S['derivs']} derivations and derivations"],
                                           ["Formula Book", "📒", "Every formula on one page"]])])
    BR = {
        "A-level": ("The materials topics shared by A-level Physics, Chemistry and Design & Technology.", [["A-level", 1, 6]]),
        "Year 1": ("The foundations of a materials degree: crystals, defects, diffusion, strengthening, phase diagrams, polymers and ceramics.", [["University Year 1", 7, 14]]),
        "Year 2": ("Why phases form, how alloys are heat-treated and how materials fail.", [["University Year 2", 15, 21]]),
        "Year 3": ("Advanced topics: plasticity, fracture mechanics, viscoelasticity, composites, functional materials and characterisation.", [["University Year 3", 22, 27]]),
    }
    for name, (txt, parts) in BR.items():
        out[f"{name} Chapters.md"] = hub_page_tab("Chapters", name, f"{name}", txt, [dv("chapters", {"parts": parts})])
    tn = lambda k: S["tr_counts"].get(k, {"qbank": S["qbank"], "chq": S["chq"], "mini": S["minis"], "mock": S["qbank"], "paper": S["papers"], "srs": S["eqns"] + S["defs"], "glossary": S["defs"], "walk": nch}.get(k))
    out["Trainers.md"] = join(
        fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]), site("Trainers"), back([["00 Home", "⌂ Home"], [None, "Trainers"]]), subnav(SUB["Trainers"], "Overview"),
        dv("zenprac", {"trainers": [[k, p, i, d, g, tn(k)] for k, p, i, d, g, _ in TRAINERS], "counts": {"cards": S["cards"], "qbank": S["qbank"], "drill": S["drill"], "papers": S["papers"], "minis": S["minis"]}}),
        "## Review\n" + cards([["Spaced Review", "🔁", "Formulae, definitions and misses, spaced"], ["Mock Exams", "⏱️", "Timed, auto-marked, grade estimate"], ["Build the Derivation", "✍️", "Put each derivation in order"], ["Redo Mistakes", "♻️", "Everything you got wrong, spaced out"]]),
        "## Chapter by chapter · 40 per chapter\n" + lede("Every chapter's Trainers tab has its own 40 quick rounds, built from that chapter alone.") + "\n\n" + dv("ctrain", raw="{hub: true}"),
        pagefoot([("00 Home", "⌂ Home")]))
    out["Labs.md"] = hub_page("Labs", "Four labs to try things out in. Each has short missions that check what you built and count towards your level and badges.", [
        cards([[p, i, d] for k, p, _, _, _, i, d, _, _ in LABS]),
        "## Which chapter goes with which lab\n| Lab | Chapters |\n|---|---|\n| [[Phase Diagram Lab]] | [[12 Simple Notes\\|12 Phase diagrams]], [[17 Simple Notes\\|17 Steels]] |\n| [[Tensile Tester]] | [[03 Simple Notes\\|3 Stress–strain curves]], [[13 Simple Notes\\|13 Polymers]] |\n| [[Unit Cell Viewer]] | [[07 Simple Notes\\|7 Crystal structures]], [[08 Simple Notes\\|8 Miller indices and XRD]] |\n| [[Materials Chart]] | [[06 Simple Notes\\|6 Choosing materials]] |"])
    for k, p, _, _, _, i, d, l, ab in LABS:
        out[f"10 Labs/{p}.md"] = tool_page(p, "Labs", l, [dv("lab", {"m": k})], ab, extra_css=("oc-tool", "oc-labs"), tags=("oc/labs",))
    out["Look Up.md"] = hub_page("Look Up", "Reference pages for when you need a formula, a value or a definition quickly.", [
        cards([["Formula Book", "📒", "Every formula, by level"], ["Materials Data", "📊", "47 materials, typical properties"], ["Spec Checklist", "✅", "Course spec + notes, red/yellow/green"],
               ["All Equations", "🧮", "Every formula, searchable"], ["All Definitions", "📖", "Every definition, searchable"], ["Derivation Index", "✍️", "Every derivation by chapter"],
               ["Command Words", "🗝️", "What each exam word asks"], ["Free Books", "📚", "Free textbooks to read alongside"], ["Search", "🔎", "Search the whole site"]])])
    out["Explore.md"] = hub_page("Explore", "The course as a whole: how the chapters connect, and somewhere calm to work.", [
        "## Big picture\n" + cards([["Chapter Mind Maps", "🕸️", "Each chapter on one page"], ["Course Map", "🗺️", "How the 27 chapters build on each other"]]),
        "## Your space\n" + cards([["Study Ambience", "🌙", "Calm full-screen focus mode"], ["Look and Feel", "🎨", "Accent colour, text size, width"]])],
        css=("oc-hub", "oc-explore"))
    out["Progress.md"] = hub_page("Progress", "Your level, quests, badges and the numbers behind them.", [
        dv("syncnote"), dv("decks", raw="{silent: true}"), dv("zprog"),
        "## Level, quests and trophies\n" + dv("game", raw='{panel: "overview"}'),
        "## Revision tools\n" + dv("revstats"), dv("xmark", raw="{summary: true}"),
        cards([["All-Time Stats", "📈", "Everything, all time"], ["Quests and Records", "🗺️", "Quests and bests"], ["Badges", "🏅", "Bronze to diamond"], ["Weak Spots", "🔥", "Where marks are lost"],
               ["Progress Report", "📊", "This week vs last"], ["Focus Timer", "⏱️", "Timed sessions"], ["Labs", "🧪", "Missions in all four labs"]])])
    out["Practise.md"] = join(fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]), site("Trainers"), back([["00 Home", "⌂ Home"], [None, "Practise"]]), "# Practise", lede("Moved: everything is on the Trainers page."), cards([["Trainers", "🎯", "Open Trainers"]]))

    T = "08 Study Tools/"
    keys = dv("keys")
    out[T + "Question Bank.md"] = tool_page("Question Bank", "Trainers", f"{S['qbank']:,} exam-style questions across all {nch} chapters · multiple choice, written and worked questions",
                                            [dv("qbank"), keys], "Filter by chapter, type and level, type your answer and press Mark my answer: answers are auto-marked against the mark scheme (the final answer is checked properly and correct working earns the method marks), and you can change the mark or mark it yourself. Your marks feed [[Weak Spots]] and the [[Progress Report]]. Questions you drop marks on come back sooner.")
    out[T + "Chapter Questions.md"] = tool_page("Chapter Questions", "Trainers", f"{S['chq']:,} practice questions from every chapter, auto-marked", [dv("chq")],
                                                "Every chapter's Practice Questions in one place: written questions and worked questions with full solutions. Pick a chapter, type an answer and it is marked against the mark scheme.")
    out[T + "Daily 10.md"] = tool_page("Daily 10", "Trainers", "Ten mixed questions a day from every trainer, weighted to your weak chapters", [dv("daily"), keys],
                                       "The same ten all day, so you can stop and come back. Wrong answers go into your [[Trainer Mistakes Deck]]. Finishing it every day builds your streak and Daily 10 badges.")
    out[T + "Mock Exams.md"] = tool_page("Mock Exams", "Trainers", "Pick chapters and a length, sit it against the clock, then it is auto-marked with a grade estimate", [dv("mock"), keys],
                                         "Built from the Question Bank. Every mark can be changed or self-marked. Leaving the page keeps your place.")
    out[T + "Redo Mistakes.md"] = tool_page("Redo Mistakes", "Trainers", "Every question you got wrong in the trainers, banks, chapter questions and papers", [dv("redo"), keys],
                                            "A mistake comes back the day after you made it. Get it right and it comes back 3 days later; get it right again and it is cleared.")
    out[T + "Spaced Review.md"] = tool_page("Spaced Review", "Trainers", "Formulae, definitions and every question you missed, on one spaced schedule", [dv("srs"), keys],
                                            "Say the answer, check it, then rate how well you knew it. Good answers come back later and weak ones sooner.")
    out[T + "Glossary Quiz.md"] = tool_page("Glossary Quiz", "Trainers", f"{S['defs']:,} definitions from all {nch} chapters · read the definition, type the term", [dv("glossary"), keys],
                                            "Spelling slips and British/US spellings still count. Close answers get half credit. Switch to *multiple choice* for a quicker round. Terms you miss come back more often.")
    out[T + "Mini Papers.md"] = tool_page("Mini Papers", "Exam Prep", f"{S['minis']} mini papers: 30 minutes, 30 marks, each from one level (A-level, Year 1, 2 or 3)", [dv("mini")],
                                          "Pick a paper and start the clock. When you finish, each answer is auto-marked against the mark scheme: tick or untick any mark point to change it, or switch to self-marking and award the marks yourself.", tags=("oc/study-tools",))
    out[T + "Revision Planner.md"] = tool_page("Revision Planner", "Exam Prep", "A day-by-day plan to your exam date", [dv("planner")])
    out[T + "Spec Checklist.md"] = tool_page("Spec Checklist", "Exam Prep", f"Two checklists: the **Course spec** ({S['spec']} learning outcomes) and the **Notes spec** (every section of the notes, with its key points)", [dv("spec")],
                                             "Rate each line *Not yet*, *Shaky* or *Got it*. Open a block to see its points, use *read* to jump to that section of the notes, and *practise* to open the Question Bank on that chapter. Your ratings are saved separately for each tab.")
    out[T + "All-Time Stats.md"] = tool_page("All-Time Stats", "Progress", "Everything you have done, all time", [dv("decks", raw="{silent: true}"), dv("game", raw="{silent: true}"), dv("zprog", {"all": True}), "## Your year, bests and chapters\n" + dv("alltime")])
    out[T + "Progress Report.md"] = tool_page("Progress Report", "Progress", "This week against last week", [dv("decks", {"silent": True}), dv("progress")])
    out[T + "Quests and Records.md"] = tool_page("Quests and Records", "Progress", "Weekly quests, personal bests and records", [dv("decks", raw="{silent: true}"), dv("game", raw='{panel: "quests"}')])
    out[T + "Badges.md"] = tool_page("Badges", "Progress", "Bronze, silver, gold, platinum and diamond, then prestige", [dv("decks", {"silent": True}), dv("badges")])
    out[T + "Weak Spots.md"] = tool_page("Weak Spots", "Progress", "Where you lose marks, from your papers, trainers, recall checks and mistake log", [dv("heatmap")],
                                         "Red is weakest, grey has no data yet. *Focus next* combines every measure, with buttons to practise that chapter or open its level drill. *Weakest question types* comes from the drills, so you can see exactly which kind of question costs you marks. Click any chapter to open its notes.")
    out[T + "Focus Timer.md"] = tool_page("Focus Timer", "Progress", "Timed focus sessions that count towards your level", [dv("focus")])
    out[T + "Study Plan.md"] = tool_page("Study Plan", "Exam Prep", "What to do next, chapter by chapter", [dv("plan")])
    out[T + "Free Books.md"] = tool_page("Free Books", "Look Up", "Free, legal textbooks that go with these notes", [FREE_BOOKS])
    out[T + "Search.md"] = tool_page("Search", "Look Up", "Search chapters, definitions, formulae, trainers and papers", [dv("search")])
    out[T + "Study Tools.md"] = tool_page("Study Tools", "Trainers", "Every tool on one page", [cards([[t[1], t[2], t[3]] for t in TRAINERS])])
    E = "06 Exam Prep/"
    out[E + "Exam Prep.md"] = join(
        fm(["oc-wide", "oc-site"], ["oc/exam-prep"]), site("Exam Prep"), back([["00 Home", "⌂ Home"], [None, "Exam Prep"]]), subnav(SUB["Exam Prep"], "Overview"),
        "# Exam Prep", lede(f"{S['papers'] - nch} full practice papers (A-level and university years 1–3), a paper for every chapter, and {S['minis']} mini papers, all with mark schemes"),
        about("Type your answers straight into any paper: each part is auto-marked against the mark scheme, you can change any mark, and the total fills itself in. Press Save to log it here (or tick the next Redo box and type your score by hand). Then log what you dropped in the [[Mistake Log]]: it rebuilds the [[Missed Topics Deck]] automatically."),
        cards([["Practice Papers", "📄", f"{S['papers']} papers + mark schemes"], ["Mini Papers", "⏱️", f"{S['minis']} papers, 30 min, 30 marks"], ["Mock Exams", "🕐", "Pick chapters + length, grade estimate"],
               ["Revision Planner", "🗓️", "Daily plan to a goal date"], ["Spec Checklist", "✅", "Course spec + notes"], ["Formula Book", "📒", "Use it in every paper"]]),
        dv("decks", raw="{silent: true}"), dv("xmark", raw="{summary: true}"), dv("exam-prep", {"papers": "all"}),
        "## Decks\n- [[Missed Topics Deck]] – from your mistakes\n- [[Weekly Interleaved Deck]] – a new mix of chapters every week\n- [[Trainer Mistakes Deck]] – from the trainers",
        pagefoot([("00 Home", "⌂ Home")]))
    out[E + "Practice Papers.md"] = tool_page("Practice Papers", "Exam Prep", f"{S['papers']} papers written for this course, each with a full mark scheme", [dv("grades", raw="{summary: true}"), S["paper_list"]],
                                          "A-level papers are 50 marks in 1 hour. University papers are 80 marks in 2 hours. Chapter papers (CH01–CH27) test one chapter each. Type your working into the answer boxes: each part is auto-marked against the M/A/B mark scheme, the final answer is checked properly, and you can change any mark.", extra_css=(), tags=("oc/exam-prep",))
    out[E + "Mistake Log.md"] = tool_page("Mistake Log", "Exam Prep", "After marking a paper, add one line per dropped mark. Each mistake becomes a flashcard in the [[Missed Topics Deck]], together with related cards from that chapter.", [dv("mistakes")], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Missed Topics Deck.md"] = tool_page("Missed Topics Deck", "Exam Prep", "Flashcards built from your Mistake Log", [dv("decks", {"make": "missed"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Weekly Interleaved Deck.md"] = tool_page("Weekly Interleaved Deck", "Exam Prep", "A new mix of chapters every week", [dv("decks", {"make": "interleaved"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Trainer Mistakes Deck.md"] = tool_page("Trainer Mistakes Deck", "Exam Prep", "Flashcards from everything you got wrong in the trainers", [dv("decks", raw='{make: "trainer"}')], extra_css=(), tags=("oc/exam-prep",))
    X = "09 Explore/"
    ex = dict(extra_css=("oc-tool", "oc-explore"), tags=("oc/explore",))
    out[X + "Chapter Mind Maps.md"] = tool_page("Chapter Mind Maps", "Explore", "Each chapter as a mind map built from its Simple Notes, with links to the chapters it connects to.", [dv("mindmap")], **ex)
    out[X + "Study Ambience.md"] = tool_page("Study Ambience", "Explore", "A calm full-screen focus mode", [dv("ambience")], **ex)
    out[X + "Look and Feel.md"] = tool_page("Look and Feel", "Explore", "Accent colour, text size and page width", [dv("looks")], **ex)
    out[X + "Course Map.md"] = tool_page("Course Map", "Explore", "How the chapters build on each other, from A-level to the third year of a degree.", [S["course_map"]], **ex)
    # trainer pages
    TR = T + "Trainers/"
    for k, page, icon, desc, grp, script in TRAINERS:
        if script != "trainer":
            continue
        n = S["tr_counts"].get(k, 0)
        out[TR + page + ".md"] = tool_page(page, "Trainers", f"{desc} · {n:,} in the pool · {grp}", [dv("trainer", {"id": k}), keys], S["tr_about"].get(k, ""))
    out[TR + "Step-by-Step Walkthroughs.md"] = tool_page("Step-by-Step Walkthroughs", "Trainers", f"One worked example for each of the {nch} chapters, revealed a step at a time · Understanding", [dv("walk")],
        "Read the question, then think about each prompt before you reveal the step. Try the whole question yourself first if you can: press *Show the answer only* to check. Mark each walkthrough as *Got it* or *Again* and the ones you found hard come back first.")
    return out
