---
name: high-impact-frontend-ui
description: "Build or repair responsive UI components, forms, tables, charts, dialogs, CSS, tokens, keyboard behavior and design systems in an existing frontend. Use for implementation and visual accessibility defects. Not for stale or racing data (use high-impact-frontend-state); user research or prototypes (use high-impact-ux-design)."
---

# High-Impact Frontend UI

## First decision
Choose the native element or existing primitive that matches the action. Trace focus, visible labels, feedback, recovery and persistence from entry to exit. Match the requested design and real content. See [Accessible component acceptance checks](references/decision-guide.md) for edge cases and worked examples.

Read [UI library and component decisions](references/ui-library-decisions.md). Inspect existing design tokens, component APIs, CSS conventions, screenshots/user assets and accessibility constraints. Use user's own or original visually distinct design. Prefer reusable native semantic elements and existing primitives before adding a UI framework. Verify current official library docs and compatibility at implementation time.

- Design around actual user workflow and content, not decoration. Establish hierarchy, coherent spacing and alignment, typography, color contrast, clear actions and necessary status. Avoid filler badges, redundant labels, placeholder metrics or unnecessary layout wrappers. Reuse meaningful tokens and variants; avoid one-off magic numbers where token applies.
- Keep feature-specific components near feature; shared primitives have clear typed prop/slot contracts, composition and accessibility. Extract real repetition only, no needless wrapper/forwarding layers. Use CSS for layout and visual state, pure computed state for behavior; stable list identity; avoid state toggles for simple CSS interaction.
- Use semantic HTML/native controls first, visible keyboard focus, logical tab order, labels, accessible names, appropriate live feedback. Dialog/menu/combobox should respect semantics, focus restoration, escape and keyboard navigation; choose tested primitive if custom complexity warrants it. Respect reduced motion and color contrast. Don't rely solely on color/hover or inaccessible custom div controls.
- Build responsive layout with intrinsic sizing/grid/flex, container/media queries as supported, sensible breakpoints and flexible content; test real mobile/desktop sizes, long strings, zoom, keyboard, RTL/locales where required. Tables, charts and maps need readable labels and fallback/accessibility, correct data and bounded rendering.
- Every visible required action must work, including loading, empty, error, permission, retry, confirmation where warranted, and recovery. Do not claim integrated UI for fake data, inert controls or client-only permission. Use real data endpoints or explicitly labeled prototype fixtures. Keep error/feedback near action and preserve user intent.
- Validate actual rendered views and interactions, not just build/lint. Run relevant visual/interaction and accessible behavior tests, check keyboard and responsive layouts, report limitations and remaining failures. Preserve real UI contract when refactoring.
