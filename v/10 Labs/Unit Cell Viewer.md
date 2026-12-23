---
cssclasses: ["oc-wide", "oc-tool", "oc-labs", "oc-site"]
tags: ["oc/labs"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Labs|Labs]]** [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Labs", "Labs"], [null, "Unit Cell Viewer"]]})
```

> [!subnav]
> [[Labs|Overview]] [[Phase Diagram Lab|Phase diagrams]] [[Tensile Tester|Tensile tester]] **Unit cells** [[Materials Chart|Materials chart]]

# Unit Cell Viewer

> [!lede]
> Turn a crystal in three dimensions, grow the atoms until they touch, and cut it with any plane.

> [!about]- How this page works
> Drag to turn. Slide **Atom size** to the end to see atoms touch along the close-packed direction. For cubic crystals type Miller indices to show the plane, its spacing and whether X-rays see it. For negative indices the origin moves to another corner, as you would do on paper. Theory: chapters [[07 Simple Notes|7]] and [[08 Simple Notes|8]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/lab", {"m": "cell"})
```

> [!pagefoot]
> [[Labs|← Back to Labs]] [[00 Home|⌂ Home]]
