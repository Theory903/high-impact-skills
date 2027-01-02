---
name: high-impact-frontend-ui
description: Implement or repair production UI components, layout, and accessibility in an existing frontend — dialogs and focus traps, forms, tables, menus, responsive CSS, design tokens, keyboard behaviour, design-system primitives. Use for component/layout/accessibility defects and visual implementation against a design. Not for building a whole page/feature with API wiring (high-impact-frontend), stale or racing data behind a correct-looking control (high-impact-frontend-state), onboarding-flow or journey design (high-impact-ux-design), visual hierarchy/polish judgement (high-impact-design-taste), or a measurably slow table/chart (high-impact-frontend-performance).
---

# High-Impact Frontend UI

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [frontend](../high-impact-frontend/SKILL.md) · [frontend-state](../high-impact-frontend-state/SKILL.md) · [ux-design](../high-impact-ux-design/SKILL.md) · [design-taste](../high-impact-design-taste/SKILL.md) · [frontend-performance](../high-impact-frontend-performance/SKILL.md).

## First decision

Choose the native element or existing primitive that matches the action, then trace focus, visible labels, feedback, recovery, and persistence from entry to exit. "Make it look better" usually means the main action or information order is unclear; fix hierarchy before decoration. Remove elements first, then use the native control or existing component, then CSS — a custom component is justified only when those cannot do it. If the flow or content order is the real problem, that is ux-design; if the control shows wrong data, that is frontend-state. Say so and hand over rather than styling over it.

## Working rules

### Start from what exists

- Inspect design tokens, component APIs, CSS conventions, screenshots/assets, and accessibility constraints before writing anything. Reuse meaningful tokens and variants; one-off magic numbers where a token applies are future inconsistency.
- Keep feature-specific components near the feature; shared primitives get clear typed prop/slot contracts and composition. Extract real repetition only — no wrapper or forwarding layers that add a name and nothing else.
- Use CSS for layout and visual state, pure computed values for behaviour, stable list identity. Avoid state toggles for what CSS interaction already does.
- Verify current official docs and version compatibility before adopting or upgrading a UI library; prefer existing primitives over a new framework. Use the user's own or original design; do not reproduce a proprietary UI exactly without permission.

### Semantics and accessibility are the component

- Semantic HTML and native controls first: button for actions, link for navigation, real inputs with visible labels and accessible names, logical tab order, visible keyboard focus.
- Dialogs, menus, and comboboxes carry a contract: correct role/semantics, focus moves in on open and is trapped while modal, Escape closes, focus returns to the invoker on close, arrow-key navigation where the pattern expects it. If hand-rolling that contract is error-prone, use a tested primitive — that is the lazy-smart move, not a defeat.
- Never rely on colour or hover alone; respect reduced motion; meet contrast requirements with measured ratios, not eyeballs. Starting-point thresholds (verify against the project's standard): body text contrast 4.5:1, large text 3:1, touch targets about 44px, focus indicator clearly visible at 200% zoom.
- Status changes need appropriate live feedback; errors sit near the action, name the fix, and preserve what the user typed.

### Layout that survives real content

- Build with intrinsic sizing, grid/flex, and container/media queries as supported; breakpoints follow content breaking, not device names.
- Test long strings, empty and error states, zoom, other languages/RTL where required, and small and large widths with real content — placeholder text hides every layout bug.
- Tables, charts, and maps need readable labels, an accessible fallback or summary, correct data, and bounded rendering for large sets.
- Every visible required action works, including loading, empty, error, permission, retry, and confirmation where warranted. Inert controls and fake data presented as integrated UI are defects, not placeholders.

### Failure modes

- **Div soup:** clickable divs, no keyboard path, no accessible name. Fix: native element first; custom only with the full keyboard/focus contract.
- **Focus lost:** dialog opens without moving focus, closes and dumps focus at page top. Fix: trap + restore, tested by keyboard alone.
- **Design-only widths:** perfect at 1440px, clipped at 360px or with a long German label. Fix: real content at target sizes before sign-off.
- **Token drift:** near-duplicate colours/spacings per component. Fix: map to existing tokens; add a token only as a deliberate system decision.

### Worked example

Input: "The delete confirmation dialog is broken for keyboard users." Decision: check the contract before the styling — focus entry, trap, Escape, focus return, accessible name. Bad: add `tabindex` to the overlay div and a brighter button. Good: use the existing dialog primitive (or native `<dialog>`), focus lands on the least destructive action, Tab cycles inside, Escape cancels, focus returns to the Delete button, screen reader announces title and consequence. Output shape: contract faults found, primitive used, keyboard walkthrough result, widths/zoom checked.

## Gates

- Approval before: adding a UI framework, changing shared tokens/primitives other features depend on, or breaking a component's public prop contract.
- No accessibility claim from an automated checker alone; WCAG conformance claims need scoped manual evidence and are stated as such.
- No visual sign-off from a mockup when a rendered view exists to check.

## Verification

- Junior: matches the design, works by keyboard, has labels, holds at small and large widths.
- Senior: long text, empty/error states, zoom to 200%, focus return, measured contrast, touch targets, reduced motion, RTL/locales where required.
- Staff: does this belong in the design system or only here; would changing the flow remove the component?
- Check the actual rendered view on a real device or closest browser/viewport set, run relevant visual/interaction/accessibility tests, and report limitations and remaining failures plainly.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-ux-design](../high-impact-ux-design/SKILL.md) | Flow or content order is the real problem |
| [high-impact-design-taste](../high-impact-design-taste/SKILL.md) | Hierarchy/polish judgement, not implementation, is undecided |
| [high-impact-frontend-state](../high-impact-frontend-state/SKILL.md) | The control shows wrong or late data |
| [high-impact-frontend-performance](../high-impact-frontend-performance/SKILL.md) | A table, chart, or animation is measurably slow |
| [high-impact-frontend](../high-impact-frontend/SKILL.md) | The fix grows into whole-page wiring and acceptance |
| [high-impact-writing](../high-impact-writing/SKILL.md) | Labels, errors, or help text are unclear |

## Output format

Lead with the component contract now met (semantics, keyboard, focus, states). Then: primitive/token decisions, widths and devices checked, measured accessibility evidence, tests run, known limitations, next step.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Verify live before citing a criterion, pattern, or support claim; cite the source beside the component decision it settles.

- Official/standards: W3C WAI-ARIA Authoring Practices Guide (APG) — FOR the keyboard/focus/role model of each widget pattern (dialog, tabs, combobox, menu); if you use the role, implement its keyboard model. W3C WCAG 2.2 (Recommendation, Oct 2023) — FOR contrast, focus-visible/not-obscured, target-size, and name/role/value acceptance. MDN Web Docs (Mozilla) — FOR native element semantics and CSS behaviour before custom widgets. WHATWG HTML Living Standard — FOR what native elements already provide (dialog, details, input types) so ARIA is not reinventing them.
- Books: Heydon Pickering, *Inclusive Components* (2019) — FOR robust accessible patterns for accordions, tabs, toggles, tables, modals. Adam Wathan & Steve Schoger, *Refactoring UI* (2018) — FOR hierarchy/spacing/type decisions from constrained scales instead of one-off values. Brad Frost, *Atomic Design* (2016) — FOR component composition levels and where a piece belongs in the system. Alla Kholmatova, *Design Systems* (2017) — FOR whether a pattern is a shared language (functional + perceptual) or a one-off, and its governance cost.
- Academic/HCI: Paul M. Fitts, "The Information Capacity of the Human Motor System in Controlling the Amplitude of Movement", *Journal of Experimental Psychology* (1954) — FOR target size/distance reasoning on frequent or destructive actions.

## Top 1% vs average

Average builds the visual state: divs with click handlers, hover-only affordances, focus outline removed, one viewport checked. Top 1% builds the contract: native semantics first, APG keyboard model implemented and tested, visible focus, measured contrast, every state (disabled/loading/error/long content/zoom) designed, tokens from a constrained scale, and evidence from keyboard-only and narrow/wide checks. The tell: average shows a screenshot; top 1% can tab through it blind and every control announces name, role, and state.
