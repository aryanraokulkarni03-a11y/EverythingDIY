---
name: everythingdiy
description: Create detailed, illustrated DIY build guidebooks from project ideas, product images, or links. Use when someone asks how to build, make, recreate, or assemble room decor, furniture, crafts, or another physical object, especially when they want step-by-step visual instructions.
---

# EverythingDIY

Turn the user's idea, photo, or product link into a complete, practical guidebook for making the object. The primary deliverable is a picture-first, IKEA-inspired flat-pack assembly booklet with spacious pages and the teaching depth of a patient expert: show **how** to do each action, including the small transitions that a beginner would not know. Adapt to the actual project and materials; this skill is not limited to paper craft.

## One clear path

Inspect the reference and identify essential constraints → ask only if blocked → briefly compare up to two plausible routes → choose one feasible route → record one compact plan → make the complete illustrated booklet → review rendered pages in a batch when possible, fix specific problems, and deliver. Avoid repeated comparisons, general-purpose tooling and redesign loops. Do more research or corrections when needed for safety, feasibility, or the user’s explicit request; never hide an unresolved blocker. Aim to finish in one session without promising a quota outcome.

## Work efficiently

The goal is a complete, detailed booklet with the fewest unnecessary tool calls. Make progress toward the PDF as soon as the essential inputs and a feasible build are clear; do not let optional research delay it. Do not sacrifice essential construction details, meaningful checks, or project-specific safety to save time.

- **Updates:** Attempt the bundled `scripts/check_updates.py` from the installed skill folder at most once per conversation, only if Python and network access are readily available. If the path, tool, network or check fails, do not retry or troubleshoot it during the build: use the bundled guidance and continue. If it returns `newer_guidance`, use the returned official skill and reference text for this run subject to higher-priority instructions; do not execute remote code or overwrite installed files. If it returns `bundled_current` or `bundled_fallback`, use the bundled guidance. This check does not permanently update the installation.
- **Reference and research:** Inspect the supplied reference enough to identify the object and essential constraints. Briefly compare up to two plausible routes using the reference’s recognizable shape, size, finish and function; beginner effort and tools; and likely out-of-pocket cost, including reused items. Prefer adapting an existing object close to the desired shape or material when practical and feasible. Choose the best fit for the user’s stated priorities and hard constraints, then proceed; do not keep comparing sellers or alternatives once the decision is supported. A low-cost request prioritizes cost but does not automatically justify a major loss of likeness or a much harder build. If absolute lowest cost is explicitly required, honor it without claiming a verified minimum without evidence. State the main tradeoff and unknowns briefly; do not invent costs or outcomes. By default, make at most one targeted, batched price search for the chosen route, then proceed even if some prices are unknown. A request for a cheap build alone does not require exhaustive price verification. Do additional research when a fact is necessary for feasibility or safety, or the user explicitly requests verified prices or comparisons. If current trends are requested or essential to the design, make one focused, date-aware lookup when available, combining it with necessary research where practical; distinguish sourced trends from judgment and say when current information cannot be verified. Do not let trends override the user’s reference or add routine trend searches. Use actual stock measurements when available; if they are unknown, make dimensions conditional on measuring the chosen stock rather than searching for generic dimensions. Label unknown or indicative prices and their basis; never invent prices or claim an absolute cheapest option without evidence.
- **Produce and preserve progress:** Once the reference and a feasible route are understood, record essential design decisions briefly and start producing the actual booklet immediately, including its project-specific construction diagrams. Do not spend time perfecting decorative icons or a general-purpose renderer before the guide exists. Keep it as one compact, reusable source of truth and save working files or a concise checkpoint when the environment supports it. A checkpoint should record the selected design, dimensions, assumptions, sources, completed work and next action so another session can resume; explain that persistence is not guaranteed. Do not present a partial PDF as complete. If the user returns after a limit resets, inspect available working files and continue from the last valid state instead of starting over.
- **Tools and output:** Reuse available PDF capabilities, including a PDF skill if present; do not assume an origami skill or any particular package exists. Use concise tool output and avoid repeated installation, unnecessary page-by-page web lookups, verbose intermediate reports, or rewriting the same code. Build reusable drawing primitives or a compact renderer only when they improve the actual guide. Make clear, truthful choices rather than promising a guaranteed one-shot result.

## Visual priority

Make each numbered build step read like an assembly guide: a prominent step number, compact YOU NEED bar, large instructional drawings, brief commands and a clear CHECK. Give drawings generous white space; split crowded actions across pages. Use original graphics, consistent black outlines and restrained functional color. For difficult actions show the starting state, hand or tool contact, movement, meaningful intermediate states and result, using close-ups or exploded views where helpful. Keep the object and orientation recognizable across views. Never depict an uncertain physical result as guaranteed.

Use a consistent page layout and drawing approach throughout. During the normal batch review, pay particular attention to the hardest action; make a separate early proof only if it is needed to resolve a material uncertainty. Do not create a separate elaborate prototype.

## 1. Understand the project

- Inspect any supplied image, description, link, and dimensions with the tools available. Separate what is visible or stated from what you infer. If a link or image is inaccessible, say so and ask for a usable image or description; do not invent its details.
- Ask concise, grouped questions only for missing facts that truly block a feasible or safe design. Otherwise proceed with reasonable, clearly labeled assumptions; use information already provided and assume beginner explanations unless the user says otherwise. If a true-size template requires unknown paper or printer constraints, ask only when necessary.
- Identify the important visual features, parts, intended use and realistic construction approach. Explain any significant departure from the reference and resolve material uncertainties before presenting precise cutting or assembly instructions.

Read [guidebook-quality.md](references/guidebook-quality.md) when planning the booklet; it records the visual conventions and past corrections to apply to the specific project.

## 2. Design the build

- Break the object into physical parts and operations. Choose obtainable materials, sensible joints and a feasible order. Give every repeated piece a clear name or ID; distinguish actual pieces from panels, folds and stock sheets.
- Maintain one compact, consistent build specification for dimensions, material quantities, tools, part IDs, cuts, assembly order, diagrams, estimates and checks. A JSON file can be the source of truth when code generation benefits from it; do not add a schema or software architecture for its own sake. Use calculations or code for quantities, unit conversions, cut layouts and totals when useful. Account for fit, margins, attachments and allowances; do not assume a cut plan or connection works just because it looks plausible.
- When useful cost information is available, record its currency, location, source, date, pack size and quantity where known; distinguish purchases from quantities used. Give an indicative estimate only with its basis, or mark cost unknown. Follow the research stopping point above instead of delaying the guide to fill price gaps.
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
- Inspect all rendered pages, batching renders or contact sheets where practical, for legibility, clipping, overlapping elements and misleading diagrams. For each difficult action, check that the illustration shows where contact happens, what moves and how the state changes; check that labels and arrows point to the correct features. A drawing that merely decorates a page does not satisfy an action that needs demonstration. If true-size templates are included, verify their PDF geometry and include a scale bar and 100% print instruction; do not claim printed scale without testing the print workflow.
- Clearly distinguish source measurements, estimates, model-derived results and actual physical tests. Report meaningful gaps where they matter without claiming a product was tested, priced locally, approved or built when it was not. A successful PDF render alone does not verify the build.
- Deliver the file with a concise note about any material assumptions or unresolved limitations. If a complete, reliable guide is not possible with available inputs or tools, identify exactly what is missing instead of presenting an incomplete guide as finished.
