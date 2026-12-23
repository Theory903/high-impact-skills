---
name: high-impact-ux-design
description: "Research user needs, design journeys and interactions, test usability and produce original functional HTML/CSS/JS prototypes or design handoffs. Use for UX laws, information architecture, interviews, wireframes, prototyping and research synthesis. Not for production components (use high-impact-frontend-ui)."
---

# High-Impact UI/UX Design

## First decision
Decide which uncertainty matters. Interviews explore the problem, task observation examines usability and experiments estimate changes in behavior. For an HTML request deliver the functioning prototype and label simulated effects. See [From research questions to a working prototype](references/decision-guide.md) for edge cases and worked examples.

Design for the actual user, task, context, accessibility and business outcome. Deliver the smallest coherent design that solves the problem; not a decorative dashboard or copy of someone else's design. This skill is standalone; read its own reference guides as needed. Respect user-provided assets and design references, permissions and actual research evidence. Do not invent research findings, user quotes, usability results, product metrics or claims of compliance.

## Choose the task and method

- Read [research and discovery](references/research-discovery.md) for discovery, stakeholder/user questions, research methods, qualitative/quantitative evidence, problem framing and validation.
- Read [UX laws and interaction decisions](references/ux-laws.md) for cognitive/behavioral principles, usability heuristics, accessibility and decision trade-offs.
- Read [HTML prototype and design delivery](references/html-prototyping.md) for IA, responsive components, functional prototypes, design systems, test matrix and developer handoff.

## Design workflow

1. **Frame:** determine users, jobs, business objective, tasks, constraints, platform, safety, permission, required data, device, environment and evidence. Distinguish verified facts, hypotheses and open questions. Inspect existing artifacts before asking. Ask only material questions; for reversible details make explicit assumptions and continue.
2. **Discover:** choose a research method suited to the decision, recruit representative participants where authorized, obtain consent and minimize personal data. Analyze tasks, current workflows, pain points, context and accessibility. Map real evidence to opportunity and outcome; do not infer demographics or claim interviews occurred when none did.
3. **Define:** create problem statement, JTBD, experience principles and measurable success/guardrail metrics. Model service/user journeys, information architecture, task priorities, navigation, roles, states, errors and dependencies, including edge cases. Use the appropriate artifact only if it helps the decision.
4. **Explore:** sketch viable alternatives, compare usability, comprehension, feasibility and cost. Use laws and heuristics as diagnostic guidance, not universal commands. Prefer familiar controls and honest feedback; avoid deceptive patterns, false urgency, forced consent and hidden cancellation.
5. **Prototype:** match fidelity to risk; for HTML prototypes build a coherent responsive interactive experience with real navigation and state transitions, clear demo data when needed, semantic HTML, keyboard behavior and accessible labels. Never claim a demo is a real integrated product. Preserve supplied content; use suitable legitimate visual assets rather than irrelevant decoration.
6. **Evaluate:** inspect actual rendered screens and main interactions at target mobile/tablet/desktop sizes, keyboard, zoom and long content; use task-based usability tests where possible. Compare metrics and qualitative evidence; distinguish expert evaluation, simulated scenario, and research with real participants. Fix clipping, broken flows, inaccessible controls, inconsistent states and data.
7. **Deliver:** include design intent, information architecture, components/tokens, states, behavior, accessibility, responsive rules, validation, edge cases, acceptance tests, content, dependencies and unresolved questions. For requested HTML, deliver working prototype, not just an explanation or Figma-like static screens. Report what actually works, what was tested, and what is still mock or unverified.

## Quality

Clarity before visual novelty. Use meaningful text, consistent hierarchy, spacing, accessible contrast, recognizable controls, and actual content. Reuse UI primitives without sacrificing affordance or state. Review against applicable current official accessibility requirements, platform guides and project standards; WCAG claims require scoped evidence and broader audit, not automated checks alone. Do not reproduce an existing proprietary UI exactly without permission. Do not block the user unnecessarily; if they supplied reference screens, implementation scope and branding, proceed within them.
