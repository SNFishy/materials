---
cssclasses: ["oc-wide", "oc-tool", "oc-labs", "oc-site"]
tags: ["oc/labs"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Labs|Labs]]** [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Labs", "Labs"], [null, "Tensile Tester"]]})
```

> [!subnav]
> [[Labs|Overview]] [[Phase Diagram Lab|Phase diagrams]] **Tensile tester** [[Unit Cell Viewer|Unit cells]] [[Materials Chart|Materials chart]]

# Tensile Tester

> [!lede]
> Load a sample, unload it, neck it and break it, with engineering and true stress side by side.

> [!about]- How this page works
> Press **Pull**, or drag the strain slider and stop anywhere. **Unload** shows the permanent strain that is left. **Zoom on small strains** makes the elastic part visible. Tick **Keep curves to compare** to stack materials. The curves are models built from typical values, not test data. Theory: chapters [[03 Simple Notes|3]], [[11 Simple Notes|11]] and [[13 Simple Notes|13]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/lab", {"m": "tensile"})
```

> [!pagefoot]
> [[Labs|← Back to Labs]] [[00 Home|⌂ Home]]
