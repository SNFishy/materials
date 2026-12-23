# Materials

A materials science revision app from A-level to the third year of a university degree, in the same family as OrgChem, Maths, EngRev and AstroPhys.

- **27 chapters**: A-level (1–6), Year 1 (7–14), Year 2 (15–21), Year 3 (22–27), each with full notes, simple notes, derivations, flashcards, questions, a paper, definitions and equations.
- **4 labs** with 23 missions: Phase Diagram Lab, Tensile Tester, Unit Cell Viewer, Materials Chart.
- **47 trainers** with a topic picker (chapter or subtopic), plus **40 quick trainers in every chapter** (1,080 in all), about 13,500 generated calculation questions (answers accepted with or without units), a 1,080-question bank, 67 papers with mark schemes and 100 mini papers.
- Light and dark mode, offline use, spaced review, progress, badges and sync, as in the other apps. Progress is stored under its own name, so it does not mix with theirs.

## Desktop app
Windows and Mac downloads are on the [materials-desktop release](https://github.com/SNFishy/materials/releases/tag/materials-desktop). The source is `src/desktop/`, and `.github/workflows/desktop.yml` rebuilds it whenever the site changes.

## Build
Needs Python 3 with `sympy`. The site is the root of the repo; the sources are in `src/`.

    cd src && python3 build.py /tmp/materials-site && sh tools/publish.sh

Checks: `python3 tools/gentest.py` (every generated answer passes the marker), `python3 tools/rearrcheck.py` (every Rearrange It answer is right and every wrong option is wrong), `python3 tools/rawtex.py /tmp/materials-site` (no LaTeX outside maths) and `node tools/checktex.js /tmp/materials-site` (every formula renders).

- Notes and questions: `src/content/parts/*.md` (`%%%% N` starts chapter N)
- Question generators: `src/lib/mgen/`
- Labs: `src/engine-new/lab/`
- Property data: `src/lib/matdata.py`

## Sources
The notes and questions are original writing. The free sources they were checked against, and those listed as further reading, are on the app's Free Books page. Property values are typical and rounded: for learning, not for design.
