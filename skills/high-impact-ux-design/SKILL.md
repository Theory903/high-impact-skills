---
name: high-impact-ux-design
description: Design flows, journeys, and usability before production build — onboarding flow, information architecture, task success, research synthesis, wireframes, and interactive prototypes that test the uncertain step. Use when the question is what the user does, in what order, and whether they can complete it. Not for visual hierarchy/polish judgement (high-impact-design-taste), production component/dialog implementation (high-impact-frontend-ui), wiring a page to a real API end to end (high-impact-frontend), copy craft alone (high-impact-writing), or escaping the average concept itself (high-impact-antialgorithm).
---

# High-Impact UX Design

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [design-taste](../high-impact-design-taste/SKILL.md) · [frontend-ui](../high-impact-frontend-ui/SKILL.md) · [frontend](../high-impact-frontend/SKILL.md) · [antialgorithm](../high-impact-antialgorithm/SKILL.md).

## First decision

Decide which uncertainty matters, because each has a different method: interviews explore the problem, task observation examines usability, experiments estimate behaviour change. "Design a dashboard" hides the question of what the person decides or does next; if there is no next action, question the screen. Remove a step before improving it, prefer a familiar pattern, prototype only the uncertain part, and test that. For an HTML prototype request, deliver the functioning prototype and label every simulated effect as simulated.

## Working rules

### Frame and discover honestly

- Frame first: users, jobs, business objective, tasks, constraints, platform, safety, permissions, required data, device, environment, and existing evidence. Distinguish verified facts, hypotheses, and open questions in writing; inspect existing artefacts before asking, and ask only material questions — reversible details get explicit assumptions.
- Choose the research method that fits the decision; recruit representative participants where authorised, obtain consent, minimise personal data. Map real evidence to opportunity and outcome. Never invent research findings, user quotes, usability results, metrics, or compliance claims, and never imply interviews happened when none did.
- Define before designing screens: problem statement, job-to-be-done, experience principles, measurable success and guardrail metrics, journey and information architecture, task priorities, navigation, roles, states, errors, and edge cases. Use an artefact only if it helps the decision; a journey map nobody acts on is decoration.

### Explore, prototype, evaluate

- Sketch viable alternatives and compare them on usability, comprehension, feasibility, and cost. Treat UX laws and heuristics as diagnostic guidance, not universal commands. Prefer familiar controls and honest feedback; refuse deceptive patterns, false urgency, forced consent, and hidden cancellation — including when asked to add them, with a clean alternative offered.
- Match prototype fidelity to risk: paper or wireframe for flow order, interactive for comprehension and state transitions. HTML prototypes are coherent, responsive, and navigable with real state transitions, clear demo data, semantic HTML, keyboard behaviour, and accessible labels. Preserve supplied content; use legitimate visual assets, not irrelevant decoration. Never claim a demo is an integrated product.
- Evaluate on actual rendered screens at target mobile/tablet/desktop sizes, with keyboard, zoom, and long content. Use task-based usability tests where possible: give the task, watch completion, time, errors, and recovery — do not lead the participant. Starting point, to adapt: a handful of representative users per distinct segment surfaces most flow-blocking issues; it does not estimate conversion.
- Distinguish expert evaluation, simulated scenario, and research with real participants in every report. Fix clipping, broken flows, inaccessible controls, inconsistent states, and contradictory data before visual refinement; clarity before novelty.

### Deliver a buildable handoff

- Include design intent, information architecture, components/tokens referenced (not reinvented), every state (empty, loading, error, permission, success, partial), behaviour, accessibility requirements, responsive rules, validation, edge cases, acceptance tests, content, dependencies, and unresolved questions.
- Reuse existing UI primitives and patterns without sacrificing affordance or state; where the design needs a new primitive, say so explicitly so frontend-ui can cost it.
- Review against current official accessibility requirements, platform guides, and project standards. WCAG claims require scoped evidence and broader audit, not automated checks alone. Do not reproduce an existing proprietary UI exactly without permission.

### Failure modes

- **Dashboard without a decision:** charts nobody acts on. Fix: name the next action per screen or cut the screen.
- **Flow designed for the happy expert:** first use, errors, permissions, interruptions, and long content undesigned. Fix: state inventory before screens.
- **Research theatre:** invented quotes, personas from demographics, "users want" without a source. Fix: label hypothesis vs evidence; test the load-bearing assumption.
- **Prototype mistaken for product:** simulated data and dead ends presented as working. Fix: label simulation; list what is mock.
- **Dark-pattern drift:** pre-ticked consent, hidden cancel, confirm-shaming. Fix: refuse, offer the honest pattern that still converts.

### Worked example

Input: "Design our onboarding flow; signups drop off." Decision: uncertainty is where and why users abandon, so instrument/observe the current flow before redesigning; hypothesise the workspace-setup step asks for commitment before value. Bad: five prettier screens, same order, stock illustrations. Good: reorder to first useful result in under a few minutes (starting-point target, validated with users), defer optional setup, prototype the reordered flow interactively with demo data labelled, task-test with representative users, report completion/errors vs the old flow. Output shape: evidence and hypothesis separated, flow before/after, prototype link/file with mock parts listed, test method and results, handoff states and acceptance tests.

## Gates

- Approval before: contacting/recruiting users, collecting personal data, changing pricing/consent/cancellation flows, or committing build effort on an untested load-bearing assumption.
- No usability or research claim without its method and sample stated; no compliance claim from automated checks alone.
- A prototype is never handed over as production; the mock/real boundary is written on the deliverable.

## Verification

- Junior: the main task can be finished, labels are plain, every state is designed.
- Senior: first use and expert use, errors and recovery, accessibility (keyboard, zoom, contrast measured), permissions, long content, interruptions, real-device or closest-available checks at target sizes.
- Staff: is this the right moment in the journey to intervene; what does it do to trust, support load, and the rest of the product?
- Report what actually works, what was tested and how, and what remains mock or unverified.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-design-taste](../high-impact-design-taste/SKILL.md) | Visual hierarchy, restraint, or polish judgement is the open question |
| [high-impact-frontend-ui](../high-impact-frontend-ui/SKILL.md) | The design becomes production components |
| [high-impact-frontend](../high-impact-frontend/SKILL.md) | The flow must be wired to real data and accepted end to end |
| [high-impact-antialgorithm](../high-impact-antialgorithm/SKILL.md) | The concept itself is the average first idea |
| [high-impact-writing](../high-impact-writing/SKILL.md) | Wording carries the experience |
| [high-impact-business-analysis](../high-impact-business-analysis/SKILL.md) | Roles, rules, or exceptions are unclear |
| [high-impact-data-science](../high-impact-data-science/SKILL.md) | Behaviour data or an experiment must be analysed |

## Output format

Lead with the user task and the evidence/hypothesis split. Then: flow and states, prototype or handoff artefact with mock parts labelled, evaluation method and results, accessibility checks, unresolved questions, next decision with owner.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Verify live before citing a standard or heuristic set; cite the source beside the flow decision it informs, and keep evidence vs hypothesis labelled.

- Official/standards: ISO 9241-210:2019, *Ergonomics of human-system interaction — Part 210: Human-centred design for interactive systems* — FOR process legitimacy: context of use, user involvement, evaluation-driven iteration. W3C WCAG 2.2 (Recommendation, Oct 2023) — FOR accessibility requirements inside the flow (focus, target size, redundant entry, accessible authentication), not as a post-design audit. Nielsen Norman Group, "10 Usability Heuristics for User Interface Design" (Jakob Nielsen) — FOR inspection vocabulary when reporting heuristic findings; verify current wording live.
- Books: Don Norman, *The Design of Everyday Things*, revised and expanded ed. (2013) — FOR affordances/signifiers/feedback and blaming the design, not the user. Steve Krug, *Don't Make Me Think, Revisited*, 3rd ed. (2014) — FOR scannability, satisficing, and cheap frequent usability testing. Alan Cooper, Robert Reimann, David Cronin & Christopher Noessel, *About Face: The Essentials of Interaction Design*, 4th ed. (2014) — FOR goal-directed design and interaction patterns. Jesse James Garrett, *The Elements of User Experience*, 2nd ed. (2010) — FOR separating strategy/scope/structure/skeleton/surface so surface polish does not mask a broken structure.
- Academic/HCI: Jakob Nielsen & Rolf Molich, "Heuristic Evaluation of User Interfaces", ACM CHI 1990 — FOR what heuristic inspection can and cannot find, and why multiple evaluators beat one. Paul M. Fitts, *Journal of Experimental Psychology* (1954) — FOR target size/distance in flow-critical actions.

## Top 1% vs average

Average redesigns screens from opinion: prettier same-order steps, invented personas and quotes, happy-path expert flow, research theatre. Top 1% starts from the user's task and evidence/hypothesis split, instruments or observes where people actually abandon, designs every state (first use, error, permission, interruption, long content), prototypes with mock parts labelled, and evaluates with a named method and sample before claiming improvement. The tell: average presents a flow; top 1% presents a flow plus what was tested, what failed, and what would change the decision.
