# HTML prototype and design delivery

Deliver a prototype aligned with fidelity, user journey and intended use. Use HTML/CSS/JS by default for standalone HTML request, minimal dependencies, original visuals and existing user assets, not a production framework unless requested/needed. Distinguish simulation from actual persistence/integration; no production credentials or private real user data in a demo.

## Artifacts choose by decision

| Artifact | Use when | Include |
|---|---|---|
| User flow | Task paths and decisions | entry, actors, actions, guard/branch, success/failure/cancel |
| Sitemap / IA | Sections, navigation, hierarchy | labels, grouping, access, search/filter/navigation |
| Task flow / journey | User sequence/context | trigger, goal, steps, friction and recovery |
| Wireframe | Validate hierarchy/layout quickly | key content/action, no false data |
| High-fidelity UI | Validate visual hierarchy, interactions and components | accurate content, tokens, state and responsive design |
| Service blueprint | Multi-party workflow/system ownership | frontstage, backstage, handoff, dependencies |
| Design system | Real repeated elements | tokens, primitives, variants, states, rules and examples |
| HTML prototype | Try actual interaction and share | responsive semantic markup, functional scripted state, test cases |
| Developer handoff | Implement final artifact | behaviors, data contracts, accessibility, edge states, acceptance |

## Prototype implementation

1. Inventory screens, routes, entry/exit, capabilities, actors/roles and real actions. Plan smallest coherent flow. Include screens/states needed to complete task, not decoration. Keep user-supplied branding, content and assets; do not copy proprietary UI without authorization.
2. Define semantic layout (header/nav/main/etc.), responsive grid/flex, tokens (colors/type/spacing/radius/elevation/focus), native controls, composable components. Create visual hierarchy, legible information and hierarchy; meaningful text and labels only. Use images that depict actual requested concept; do not fabricate business facts.
3. Implement actual prototype interactions: links/navigation, buttons, menus, filters, search, sort, pagination, multi-step workflow, form validation, dialog and confirmation, save/cancel/back, keyboard focus, state and feedback as applicable. Use deterministic, explicitly labeled demo fixtures and clearly communicate which operations are simulated. Avoid inert visible controls, dead ends, hidden overflow, inappropriate external dependencies and fake success.
4. Use CSS for responsive and visual states; minimal JS for real behavior (centralized state, event handlers, derived values, clear names, avoid duplicate branches). Ensure accessible names, visible focus, escape, focus return, disabled and pending feedback. Use actual data only if supplied/available and authorized. No hidden network submissions.
5. Render in browser where available; inspect viewport widths, long strings, empty/loading/error/permission, disabled and focus. Interact through critical flow with pointer and keyboard. Check console, asset and navigation errors. Fix unwanted overlaps, truncation, clipped controls and dead interactions. If browser/assistive test unavailable, state clearly.
6. Provide standalone HTML or intended artifact format, exact instructions for use, relevant limitations. Keep any supporting asset paths valid. No claims prototype is deployed or production integrated without evidence.

## Screen-state matrix

| Screen/action | Default | Loading/pending | Empty | Error/retry | Unauthorized | Success | Responsive/keyboard |
|---|---|---|---|---|---|---|---|

Only implement states applicable to the scope; destructive actions need meaningful confirmation/undo if risk warrants. Account for loading latency, race, invalid input, duplicate click, failed save, session expiry, cancellation, back, long text and locale.

## Handoff contract

Give screen inventory, navigation, role/permission visibility vs backend authorization, controls and event outcomes, fields/validation/errors, data source/fixture distinction, responsive breakpoints/layout behavior, tokens and component variants, accessibility constraints, assets and acceptance test cases. Map business flow to real UI; no generic lorem or ungrounded KPIs. Explain assumptions and design choices not specified by the user. A visually polished mock, functional simulated prototype and production implementation are different deliverables.
