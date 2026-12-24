---
name: high-impact-ux-design
description: "Research user needs, design journeys and interactions, test usability and produce original functional HTML/CSS/JS prototypes or design handoffs. Use for UX laws, information architecture, interviews, wireframes, prototyping and research synthesis. Not for production components (use high-impact-frontend-ui)."
---

# High-Impact UI/UX Design

## First decision
Decide which uncertainty matters. Interviews explore the problem, task observation examines usability and experiments estimate changes in behavior. For an HTML request deliver the functioning prototype and label simulated effects. See [From research questions to a working prototype](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real users, their task and current behavior before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Design a dashboard" hides the question of what the person decides or does next. If there is no next action, question the screen.

**Shortest path here:** Remove a step before improving it. Use a familiar pattern, prototype only the uncertain part and test that.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** The main task can be finished, labels are plain, and every state is designed.
- **Senior, will it hold?** First use, expert use, errors and recovery, accessibility, permissions, long content and interruptions.
- **Staff, is it the right thing?** Is this the right moment in the journey to intervene? What does it do to trust, support load and the rest of the product?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-frontend-ui` | The design becomes production components |
| `high-impact-data-science` | Behavior data or an experiment must be analysed |
| `high-impact-business-analysis` | Roles, rules or exceptions are unclear |
| `high-impact-writing` | Wording carries the experience |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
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
