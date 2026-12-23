---
cssclasses: ["oc-wide", "oc-tool", "oc-labs", "oc-site"]
tags: ["oc/labs"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Labs|Labs]]** [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Labs", "Labs"], [null, "Materials Chart"]]})
```

> [!subnav]
> [[Labs|Overview]] [[Phase Diagram Lab|Phase diagrams]] [[Tensile Tester|Tensile tester]] [[Unit Cell Viewer|Unit cells]] **Materials chart**

# Materials Chart

> [!lede]
> Plot any two properties of 47 materials, pick a job, and see which materials win.

> [!about]- How this page works
> Choose a **Job** and the chart ranks every material by the right performance index. The dashed line joins materials that score the same; those on its better side beat it. Hide families with the buttons, or set a minimum toughness to rule out brittle ones. Values are typical, for learning only: see [[Materials Data]]. Theory: chapter [[06 Simple Notes|6]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/lab", {"m": "chart"})
```

> [!pagefoot]
> [[Labs|← Back to Labs]] [[00 Home|⌂ Home]]
