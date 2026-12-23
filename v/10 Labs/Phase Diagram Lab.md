---
cssclasses: ["oc-wide", "oc-tool", "oc-labs", "oc-site"]
tags: ["oc/labs"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Labs|Labs]]** [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Labs", "Labs"], [null, "Phase Diagram Lab"]]})
```

> [!subnav]
> [[Labs|Overview]] **Phase diagrams** [[Tensile Tester|Tensile tester]] [[Unit Cell Viewer|Unit cells]] [[Materials Chart|Materials chart]]

# Phase Diagram Lab

> [!lede]
> Move a point around three real phase diagrams. The tie line, the lever rule and a sketch of the microstructure follow it.

> [!about]- How this page works
> Drag the point, or use the sliders. In a two-phase region the coloured dots mark the two compositions and the bar lengths show the lever rule: each phase's share is the arm on the **other** side. **Cool slowly** drops the temperature so you can watch the structure form. The diagrams are simplified for learning (δ-iron is left out), so read exact values from a published diagram. Theory: chapters [[12 Simple Notes|12]] and [[17 Simple Notes|17]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/lab", {"m": "phase"})
```

> [!pagefoot]
> [[Labs|← Back to Labs]] [[00 Home|⌂ Home]]
