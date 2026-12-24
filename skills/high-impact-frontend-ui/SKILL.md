---
name: high-impact-frontend-ui
description: "Build or repair responsive UI components, forms, tables, charts, dialogs, CSS, tokens, keyboard behavior and design systems in an existing frontend. Use for implementation and visual accessibility defects. Not for stale or racing data (use high-impact-frontend-state); user research or prototypes (use high-impact-ux-design)."
---

# High-Impact Frontend UI

## First decision
Choose the native element or existing primitive that matches the action. Trace focus, visible labels, feedback, recovery and persistence from entry to exit. Match the requested design and real content. See [Accessible component acceptance checks](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real rendered screen, tokens and existing components before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Make it look better" usually means the main action or the order of information is unclear. Fix hierarchy before decoration.

**Shortest path here:** Remove elements, then use the native control or existing component, then CSS. Write a custom component only when those cannot do it.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** It matches the design, works by keyboard, has labels, and holds up at small and large widths.
- **Senior, will it hold?** Long text, empty and error states, zoom, focus return, contrast, touch targets and other languages.
- **Staff, is it the right thing?** Does this belong in the design system or only here? Would changing the flow remove the need for the component?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-ux-design` | The flow or content order is the real problem |
| `high-impact-frontend-state` | The control shows wrong or late data |
| `high-impact-frontend-performance` | A table, chart or animation is slow |
| `high-impact-writing` | Labels, errors or help text are unclear |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Read [UI library and component decisions](references/ui-library-decisions.md). Inspect existing design tokens, component APIs, CSS conventions, screenshots/user assets and accessibility constraints. Use user's own or original visually distinct design. Prefer reusable native semantic elements and existing primitives before adding a UI framework. Verify current official library docs and compatibility at implementation time.

- Design around actual user workflow and content, not decoration. Establish hierarchy, coherent spacing and alignment, typography, color contrast, clear actions and necessary status. Avoid filler badges, redundant labels, placeholder metrics or unnecessary layout wrappers. Reuse meaningful tokens and variants; avoid one-off magic numbers where token applies.
- Keep feature-specific components near feature; shared primitives have clear typed prop/slot contracts, composition and accessibility. Extract real repetition only, no needless wrapper/forwarding layers. Use CSS for layout and visual state, pure computed state for behavior; stable list identity; avoid state toggles for simple CSS interaction.
- Use semantic HTML/native controls first, visible keyboard focus, logical tab order, labels, accessible names, appropriate live feedback. Dialog/menu/combobox should respect semantics, focus restoration, escape and keyboard navigation; choose tested primitive if custom complexity warrants it. Respect reduced motion and color contrast. Don't rely solely on color/hover or inaccessible custom div controls.
- Build responsive layout with intrinsic sizing/grid/flex, container/media queries as supported, sensible breakpoints and flexible content; test real mobile/desktop sizes, long strings, zoom, keyboard, RTL/locales where required. Tables, charts and maps need readable labels and fallback/accessibility, correct data and bounded rendering.
- Every visible required action must work, including loading, empty, error, permission, retry, confirmation where warranted, and recovery. Do not claim integrated UI for fake data, inert controls or client-only permission. Use real data endpoints or explicitly labeled prototype fixtures. Keep error/feedback near action and preserve user intent.
- Validate actual rendered views and interactions, not just build/lint. Run relevant visual/interaction and accessible behavior tests, check keyboard and responsive layouts, report limitations and remaining failures. Preserve real UI contract when refactoring.
