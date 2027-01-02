---
name: high-impact-live-evals
description: >-
  Use when evaluating a live or production-bound agent/LLM system end to end,
  or blind-comparing outputs or pages against a benchmark: rubric design, golden sets, blind pairwise judging, judge-bias controls,
  human calibration, online metrics, production sampling, regression gates,
  drift alarms, and shadow/canary evaluation. Not for designing
  delegation/checker contracts -> high-impact-subagent-prompting; not for RAG retrieval metrics
  (Recall@k, chunking, faithfulness of retrieved context) -> high-impact-rag-evals;
  not for pre-ship prompt tests alone or building the LLM feature itself
  -> high-impact-ai-coding; not for attacking third-party systems
  -> high-impact-security.
---

# High-Impact Live Evals

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Ready rubrics: [evals/live-eval-rubrics.md](../../evals/live-eval-rubrics.md); authorised self-tests: [evals/prompt-injection-tests.md](../../evals/prompt-injection-tests.md).

## Stance

An eval is a measurement instrument: if a score cannot change a decision (ship, revert, escalate, retrain, re-route), do not collect it. Prefer a small trusted case set scored consistently over a large unread one. Report failures before averages — averages hide the case that costs a customer, leaks data, or misroutes money.

## First decision

Name the decision and the cost of being wrong before designing anything: what ships or stops on this result, who is harmed by a false pass, and what a false fail costs in delay. That fixes the pass bar, the sample size worth paying for, and whether a human must sign the result. Then split the system at its seams — routing, retrieval, tool use, generation, handoff — and evaluate the seam that is actually in doubt, plus one end-to-end slice to catch interactions the seams miss.

## Rubric design

- **Dimensions:** score separable qualities separately (correctness, grounding, completeness, safety/gate behaviour, cost) — never one blended "quality" score that lets fluency pay for a wrong answer.
- **Anchors:** every dimension gets written anchors for 1, 3, and 5 (2 and 4 are "between"), describing observable behaviour, not taste. "5 = every claim traceable to a source shown" beats "5 = excellent".
- **Pass thresholds:** set per dimension, in advance. Safety and grounding dimensions are vetoes: a 1–2 there fails the case however high the rest scores. State the bar before seeing results; moving it afterwards is a new eval, and must be labelled as one.
- **Evidence required:** each score must cite the span, trace step, or metric that earned it. A score with no quoted evidence is an opinion and is discarded, human or model judge alike.

## Golden sets

- **Construction:** start from real tasks — production traces, support tickets, user requests — then add deliberate edge cases: ambiguous, unanswerable, adversarial-but-authorised, and "should refuse/escalate". Each case carries input, context, expected behaviour (not one exact wording), rubric, and provenance. 30–100 read-and-agreed cases beat 1,000 generated ones nobody verified.
- **Refresh:** version the set; add every production failure as a case before fixing it; retire cases that no longer match the product, and record why. Re-baseline openly when the set changes — never compare scores across versions as if nothing moved.
- **Contamination:** golden inputs and answers must not sit in prompts, few-shot examples, fine-tuning data, or memory the agent can read. Keep a held-out slice nobody tunes against; if a case leaks into training or prompting, mark it burned and replace it.

## Pairwise and blind judging

Pairwise comparison for judging a change; absolute rubric scores for tracking over time. Blind both (strip model/version/formatting/ordering tells), randomise candidate order per case and record it, allow "tie"/"both fail", and keep judge prompt, rubric version and temperature fixed within a comparison.

## Judge bias controls

- **Position bias:** run each pair in both orders on at least a sample; if verdicts flip with order, the judge is measuring placement, not quality — report the flip rate and do not ship on that judge.
- **Length bias:** longer is not better. Cap or normalise verbosity in the rubric ("extra length without extra evidence scores down"), and check score-vs-length correlation before trusting a run.
- **Self-preference:** a model judging its own family's output inflates scores. Use a judge from a different family than the candidate where possible, and always blind identity.
- **Anchoring:** do not show the judge a reference answer, a previous score, or the hoped-for result before it scores; score first, compare to reference second. Few-shot judge examples must include low scores, or the judge learns that everything is a 4.

## Human calibration

Humans calibrate the instrument; they do not re-score everything forever. Have two humans independently score a shared sample (30+ cases) before any model judge is trusted. Measure agreement (exact and within-one point; Cohen's kappa where categories are used) and publish it with the results. Disagreements go to adjudication: a third reviewer or the rubric owner decides, and the reason is written back into the anchors — most disagreement is a rubric bug, not a rater bug. Re-calibrate whenever the rubric, judge model, or task mix changes, and spot-check a human sample of every production run.

## Online metrics

Offline scores predict; online metrics decide. Track, per task type: **task success** (goal reached without rescue), **edit distance** (how much a human changed the output before using it — normalised, and split by cosmetic vs substantive edits), **acceptance rate** (used as-is), **escalation rate** (handed to a human, and whether that was correct), plus **cost and latency** per successful task, not per call. A change that lifts rubric scores while doubling edits or escalations is a regression wearing a costume. Segment by user type, task difficulty, and language; a healthy average can hide a broken segment.

## Sampling production outputs

Sample deliberately, not conveniently: stratify by task type, outcome, and risk tier; oversample failures, escalations, and high-impact actions; keep a pure random slice so rates stay honest. Privacy is a precondition, not a cleanup step: collect only with a lawful basis and user consent where required, redact PII/secrets before storage or judging (names, emails, account numbers, free-text identifiers), restrict access to the sample store, set a retention limit, and never send raw production data to an external judge without explicit approval. If redaction would destroy the thing being evaluated, evaluate inside the boundary instead.

## Regression gates, drift, shadow and canary

- **CI/release gates:** golden-set eval runs on every prompt, model, tool, or routing change. Gate on veto dimensions first, then on aggregate movement beyond a pre-set tolerance; a gate failure blocks release until a human waives it in writing with a reason.
- **Drift alarms:** watch input mix, score distribution, escalation and edit rates, cost/latency, and judge-human agreement over time. Alarm on sustained shift, not single noisy days; every alarm gets an owner and a "what changed" check (model version, traffic mix, upstream data).
- **Shadow evaluation:** run the candidate silently on live inputs, score its outputs offline, compare against the incumbent on the same cases. No user sees shadow output; no shadow action executes.
- **Canary evaluation:** release to a small, named slice with the online metrics above watched against pre-declared abort thresholds and a rehearsed rollback. Widen only on evidence, in steps, not on a timer.

## Eval report format

```text
Decision: ship / revert / hold — and what would change it
System under test: model, prompt, tools, routing — versions
Golden set: version, size, coverage, held-out slice, changes since last run
Results: per-dimension scores vs baseline, veto failures listed first
Judge: model, rubric version, blinding, order-flip rate, human agreement
Online (if live): success, edit distance, acceptance, escalation, cost/latency
Failures: worst cases with evidence spans, grouped by cause
Risks: contamination, sampling bias, segments not covered
Next: single change to test, or gate to tighten
```

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-rag-evals | The failing seam is retrieval or grounded generation |
| high-impact-ai-coding | Fixing the prompt/feature the eval indicted |
| high-impact-security | Injection, leakage, or gate-bypass cases in scope |
| high-impact-data-science-hardcore | Sample size, significance, drift statistics |
| high-impact-grounding | Verifying claims inside evaluated outputs |
| high-impact-agent-orchestration | Multi-agent traces, handoff failures |
| high-impact-subagent-prompting | Rewriting the brief a handoff eval failed |

## Verification

- Re-run the identical set, rubric, and judge settings on the baseline; confirm the baseline reproduces before trusting any delta.
- Read the worst ten cases yourself; check each score's cited evidence actually supports it, and each veto failure is real.
- Confirm blinding held (no labels, randomised order logged), no golden case leaked into prompts or tuning, and sampled data was redacted before it reached any judge or store.
- State what the eval cannot see: uncovered segments, untested failure modes, judge agreement limits. An eval with no stated blind spot is being oversold.

## Worked example (hypothetical)

Input: support-agent replies "feel worse" after a prompt change. Decision: freeze a golden set from real tickets, score old and new blind with anchored rubric dimensions, keep grounding as a veto, calibrate the judge against two human scorers, and ship only if the regression gate passes. Bad: compare a few hand-picked chats and average scores. Output shape: decision first, veto failures before averages, scores tied to evidence, judge method and human agreement, one named next change.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1 (2023) — govern/map/measure/manage framing for ship/revert/escalate decisions; OpenAI evaluation documentation, “Evaluation best practices” (developers.openai.com) — task-specific evals, human calibration, continuous evaluation. Books: Chip Huyen, *AI Engineering* (2025) — evaluation methodology, judge limits, comparative evaluation; Chip Huyen, *Designing Machine Learning Systems* (2022) — online metrics, monitoring and regression-gate placement. Papers: Lianmin Zheng et al., “Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena” (NeurIPS, 2023) — position/verbosity/self-enhancement judge biases and human-agreement calibration; Jacob Cohen, “A coefficient of agreement for nominal scales” (*Educational and Psychological Measurement*, 1960) — Cohen’s kappa for human-calibration agreement.

## Output format

Use the eval report format above: decision first, veto failures before averages, every score tied to evidence, judge method and human agreement stated, and one named next change — never a bare score with no decision attached.
