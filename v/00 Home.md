---
cssclasses: ["oc-dash", "oc-site", "oc-home"]
tags: ["oc/home"]
---

> [!site]
> [[00 Home|Materials]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Labs|Labs]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/decks", {silent: true})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/zhome")
```

## Exam countdown and weak spots
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/countdown")
```

## Everything in Materials
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/cards", {"items": [["Chapters", "📚", "27 chapters, A-level to Year 3"], ["Trainers", "🎯", "47 trainers, plus 40 in every chapter"], ["Labs", "🧪", "Phase diagrams, tensile tester, unit cells, chart"], ["Exam Prep", "📝", "67 papers, 100 mini papers"], ["Look Up", "🔎", "Formula book, materials data, spec"], ["Explore", "🧭", "Mind maps and the course map"], ["Progress", "🏆", "Level, badges, quests"]]})
```
