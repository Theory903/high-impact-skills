# UX laws, heuristics and interaction dictionary

These are commonly applied principles, heuristics or empirical effects, not guarantees or interchangeable scientific laws. Verify precise claims with authoritative research if citing; apply contextually, balance conflicting principles, and validate on actual tasks. Avoid unsupported numerical rules and manipulative use.

| Principle / signal | Practical application | Check / limit |
|---|---|---|
| Fitts's law | Easy-to-acquire targets, adequate size/spacing, proximity to task | Motor accessibility, touch use; don't shrink critical controls |
| Hick-Hyman law | Reduce irrelevant choices, meaningful grouping/progressive disclosure | Expert scanning and visible critical choices may help; don't hide essential actions |
| Jakob's law / familiarity | Match established patterns and users' mental models | New interactions need learnability evidence; don't clone proprietary UI |
| Miller / working memory limits | Chunk information and expose context | No rigid 7-item rule; avoid requiring recall |
| Cognitive load theory | Reduce extraneous mental effort; break complex work into understandable tasks | Preserve necessary context, don't add unnecessary steps |
| Recognition rather than recall | Show labels, examples, saved context and history | Privacy and relevance |
| Aesthetic-usability effect | Coherent appearance can influence perceived usability | Beauty never establishes actual task success |
| Gestalt proximity | Group related content; separate unrelated groups | Logical relationships and screen-reader structure |
| Gestalt similarity | Consistent shapes/styles for similar roles | Distinguish destructive/primary actions |
| Gestalt common region / connectedness | Borders/shared containers and links signify relationships | Avoid over-cardification/decorative boxing |
| Gestalt continuity / closure | Support coherent scanning and predictable visual structure | Don't require recognition of incomplete ambiguous icons |
| Gestalt figure-ground | Clear foreground hierarchy/contrast | Focus and background not competing with task |
| Gestalt common fate | Motion/alignment shows grouped behavior | Reduced motion; no distracting decoration |
| Law of Prägnanz | Simplify ambiguous visual organization | Preserve semantic distinction |
| Serial-position / primacy / recency | Put key items where retrieval is easiest | Don't manipulate ordering or drop useful context |
| Von Restorff effect | Visual distinction for genuinely important items | Too many accents defeat hierarchy |
| Peak-end rule | Resolve difficult moments, clear completion and feedback | Whole journey still matters; no artificial peak marketed as quality |
| Zeigarnik effect | Preserve progress for interrupted workflows | Do not use incomplete tasks to coerce engagement |
| Goal-gradient effect | Meaningful progress on multi-step tasks | Honest increments and completion; no fake progress |
| Doherty threshold / response feedback | Respond perceptibly; show pending state promptly | Measure actual latency; no universal timing promise |
| Tesler's law | Move unavoidable complexity to the right owner, automate responsibly | Avoid hidden loss of user control |
| Occam's razor / KISS | Simplest coherent interface and explanation | Don't remove necessary safety, accessibility or content |
| Pareto heuristic | Prioritize frequent/high-value tasks using actual usage | Do not assert fixed 80/20 distribution |
| Postel-like tolerance at input | Accept reasonable valid variations, normalize transparently | Strict security and data validation; never silently corrupt data |
| Law of locality / proximity of feedback | Put messages and actions near the affected item | Global errors may require persistent summary |
| Signal-to-noise ratio / progressive disclosure | Focus on actionable content, hide only secondary complexity | Discoverability and escape/back pathways |
| Affordance and signifiers | Controls look and behave as actionable | Visible labels, states and keyboard semantics |
| Mapping and natural feedback | Controls map to expected effects; confirmation after action | Prevent false success or hidden failures |
| Mental models and conceptual models | Match domain terms and actual workflow | Validate through research; explain mismatch |
| Choice architecture / defaults | Sensible, reversible, transparent defaults | No preselected deceptive consent, hidden costs or manipulation |
| Error prevention / recovery | Valid bounds, meaningful confirmation, undo where feasible | Don't flood user with confirmations; preserve entered data |
| Progressive enhancement | Base content/actions work with appropriate capabilities | Explicit browser/device needs and graceful errors |
| Information foraging / scent | Meaningful labels and predictable destination cues | Validate via tree/first-click test |
| Accessibility / inclusive design | Semantic structure, labels, keyboard, focus, contrast, zoom/reflow, reduced motion | Manual + automated checks; verify current applicable WCAG/platform requirements |
| Consistency and standards | Reuse conventions and tokens; same terms for same concept | Consistency doesn't override actual user needs |
| Feedback and system status | Loading, success, pending, error, stale/offline states | Accurate, timely and accessible announcement |
| User control and freedom | Back, cancel, undo, draft preservation and clear exits | Respect domain constraints and safety |
| Flexibility and efficiency | Efficient keyboard/bulk actions for advanced users | Keep novice path discoverable |
| Help and documentation | Contextual concise instruction where needed | Avoid explanatory copy for obvious controls |
| Match real world | Use domain vocabulary, logical order and relevant units | Research language, localize and avoid jargon |
| Minimalist design | Remove irrelevant content, not meaningful controls | Actual user information needs |
| Help recognize/diagnose/recover | Plain-language error, cause/action, preserve work | No raw internal error or misleading remediation |

The ten classic usability heuristics (visibility, real-world match, control/freedom, consistency, error prevention, recognition, flexibility, minimalist design, error recovery, help) are represented above. Conduct heuristic review by screen/task, severity and evidence; don't treat scores as user-test results.

## Interaction and accessibility gates

Use semantic native controls and programmatic labels, document landmarks, logical heading hierarchy, keyboard operability, focus visibility/restoration, meaningful accessible names, screen-reader announcements, readable text, contrast, zoom/reflow, touch targets, reduced motion, error identification and assistance, and multilingual/RTL handling when required. Avoid hover-only or color-only, autoplay distractions, focus traps, inaccessible ARIA substitutes and motion reliance. Test applicable current standards from official sources; scope any compliance assertion. Test actual users where possible, including disabled participants with appropriate consent and accommodation.
