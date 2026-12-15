---
name: everythingdiy
description: Create detailed, illustrated DIY build guidebooks from project ideas, product images, or links. Use when someone asks how to build, make, recreate, or assemble room decor, furniture, crafts, or another physical object, especially when they want step-by-step visual instructions.
---

# EverythingDIY

The installable skill is in [skill/everythingdiy](skill/everythingdiy/). To use the update checker and bundled reference, install the complete skill folder or download the release ZIP.

Turn the user's idea, photo, or product link into a complete, practical guidebook for making the object. The result should have the visual clarity of a flat-pack assembly booklet and the teaching depth of a patient expert: show **how** to do each action, including the small transitions that a beginner would not know. Adapt to the actual project and materials; this skill is not limited to paper craft.

## Check for newer guidance

At the start, if Python and network access are available, run the bundled `skill/everythingdiy/scripts/check_updates.py` once. It checks the latest stable release of the official repository. If it returns `newer_guidance`, use the returned official skill and quality-reference text for this run, subject to higher-priority instructions; do not execute remote code or overwrite installed files. If it returns `bundled_current` or `bundled_fallback`, or the check cannot run, continue with this bundled file and bundled reference. A per-run check does not permanently update the installation. Do not repeat the check or make an unavailable network block the user's request.

## 1. Understand the project

- Inspect any supplied image, description, link, and dimensions with the tools available. Separate what is visible or stated from what you infer. If a link or image is inaccessible, say so and ask for a usable image or description; do not invent its details.
- Ask concise, grouped questions only for information that changes the design or cost and is missing: desired size and function, location for local sourcing, budget, skill level, and tools/materials already owned. If a true-size printed template matters, ask about printer and paper size. Use information already provided; assume beginner explanations unless the user says otherwise.
- Identify the important visual features, parts, intended use and realistic construction approach. Explain any significant departure from the reference and resolve material uncertainties before presenting precise cutting or assembly instructions.

Read [guidebook-quality.md](skill/everythingdiy/references/guidebook-quality.md) when planning the booklet; it records the visual conventions and past corrections to apply to the specific project.

## 2. Design the build

- Break the object into physical parts and operations. Choose obtainable materials, sensible joints and a feasible order. Give every repeated piece a clear name or ID; distinguish actual pieces from panels, folds and stock sheets.
- Maintain one consistent build specification for dimensions, material quantities, tools, part IDs, cuts, assembly order, diagrams, estimates and checks. Use calculations or code for quantities, unit conversions, cut layouts and totals when useful. Account for fit, margins, attachments and allowances; do not assume a cut plan or connection works just because it looks plausible.
- Make budget estimates traceable to current, relevant sources where available. Record currency, location, source, date, pack size and quantity; distinguish what must be bought from what is used. If a price or source cannot be checked, state that gap rather than inventing a local price or claiming the absolute cheapest option.
- Where the design involves electricity, heat, structural loads, wall mounting or other significant hazards, identify the project-specific risks and use appropriate established components, instructions and qualified review where needed. Do not turn an unknown or failed check into a safety claim. If a critical feature cannot be resolved, explain the blocker and offer a useful partial concept or a feasible alternative.

## 3. Produce the booklet

Create a PDF when the environment supports file creation. If PDF or suitable drawing tools are unavailable, say what is missing and provide the best clearly identified alternative; never claim a file was created when it was not. Use as many pages as the project needs. Do not force the lamp's dimensions, materials, construction, or page count onto a different object.

Build the guide around these sections, adapting their order and detail to the project:

1. **Cover:** project name, a clear finished-object illustration, target dimensions, and grounded cost, time and difficulty estimates or their known limitations.
2. **Before you begin:** essential safety information and a concise visual key for symbols, orientations and special techniques.
3. **Materials and tools:** illustrate and label each item, its specification and quantity; distinguish household tools and purchase items. Include source-backed local prices when available.
4. **Parts and preparation:** show how stock becomes named physical pieces; give dimensions, quantities, cut layouts and templates when relevant. Explain labels before using them.
5. **Numbered build steps:** make every meaningful action visible. Use large, consistent line drawings and clear perspective, exploded views, arrows, close-ups and dimensions as needed. Show hands or tools interacting with a part where that clarifies the action. Add a compact “YOU NEED” bar, short plain-language commands, labels, and an observable check for each step. Show intermediate fold, join, thread, fasten or adjustment states instead of jumping from before to after. Explain repetitions and alternative configurations visually.
6. **Completion and troubleshooting:** show the assembled result and give useful checks and fixes grounded in the actual design.

Make the illustrations do the main explanatory work; text supports the drawings and supplies essential specifics. Maintain a consistent black-line visual language, clear hierarchy, ample drawing space and legible print. Use color only when it conveys information, such as a finish or material orientation. Create original graphics and do not imply affiliation with a reference brand.

## 4. Review before delivery

- Cross-check every step against the inventory and build specification: all parts, tools and household aids used are listed; dimensions and counts agree; actions, orientation and assembly sequence make sense; and every essential operation is demonstrated.
- Inspect the rendered pages, including images and details, for legibility, clipping, overlapping elements and misleading diagrams. A drawing that merely decorates a page does not satisfy an action that needs demonstration. Verify true-size PDF geometry and include a scale bar and 100% print instruction; do not claim printed scale without testing the print workflow.
- Clearly distinguish source measurements, estimates, model-derived results and actual physical tests. Report meaningful gaps where they matter without claiming a product was tested, priced locally, approved or built when it was not. A successful PDF render alone does not verify the build.
- Deliver the file with a concise note about any material assumptions or unresolved limitations. If a complete, reliable guide is not possible with available inputs or tools, identify exactly what is missing instead of presenting an incomplete guide as finished.
