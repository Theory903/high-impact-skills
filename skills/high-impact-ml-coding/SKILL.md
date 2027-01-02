---
name: high-impact-ml-coding
description: Build training and fine-tuning pipelines that hold up — baseline first, data versioning and lineage, leakage control, train/val/test discipline, experiment tracking, reproducibility, GPU cost caps, checkpointing, model registry, serving, drift monitoring, and slice evaluation. Use when training, fine-tuning, or shipping a model. Not for building LLM features with prompts and tools, use high-impact-ai-coding; not for analysis or causal questions, use high-impact-data-science-hardcore; not for RAG retrieval quality, use high-impact-rag-evals.
---

# High-Impact ML Coding

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Decide what beats the baseline, and by how much, before training anything. Define the metric, the slice it must hold on, and the decision the model changes. A model that does not beat a rule, a heuristic, or a pretrained checkpoint on held-out data is a cost, not an asset — however good its training curve looks.

## Working rules

1. **Baseline first, always.** Ship the dumbest thing that works: a rule, a heuristic, majority class, last-value, or an off-the-shelf pretrained model. Every later model is judged against it on the same held-out set.
2. **Version data and lineage.** Snapshot the exact training data (content hash or dataset version), record where each row came from, how it was labelled, and what filters ran. If you cannot rebuild the dataset, you cannot debug, audit, or retrain the model.
3. **Hunt leakage before it hunts you.** Target leakage (features that encode the answer), temporal leakage (future information in past rows), preprocessing leakage (scalers/imputers fit on all data), and duplicate leakage (near-identical rows across splits). Fit every transform inside the training fold only.
4. **Train/val/test discipline.** Split before any exploration that could leak; stratify or split by time/group as the problem demands (same user, patient, or document never on both sides). Tune on validation, touch test once at the end. A test set consulted repeatedly is a second validation set with better PR.
5. **Track every experiment.** Log config, data version, code commit, seed, metrics, and artefacts for each run — including failures.
6. **Reproducibility is a feature.** Pin seeds, library and CUDA versions, and the environment (lockfile/container). Record hardware where it affects results. Expect small nondeterminism; know its size by re-running, so real improvements are distinguishable from seed noise.
7. **GPU cost discipline.** Estimate cost before the run: dataset size, steps, hardware rate, and a hard budget cap with an abort condition. Start small (subset, fewer epochs, smaller model) to validate the pipeline end to end; scale only what the small run proved. Kill runs that plateau — sunk GPU hours are not a reason to continue.
8. **Checkpoint like you will crash.** Save resumable checkpoints (model, optimiser, step, RNG state) at intervals, keep the best by validation metric separately from the latest, and test that resume actually works before the long run depends on it.
9. **Model registry and versioning.** Every shippable model gets a version tied to data version, code, config, and metrics. Promotion to production is an explicit, reversible step with the previous version one command away. Never overwrite a live model in place.
10. **Serving is part of the model.** Decide batch vs online from latency need, not habit. Measure end-to-end latency including preprocessing, set timeouts and fallbacks (baseline model, cached prediction, honest error), and load-test at expected peak before launch. Training-serving skew — different preprocessing in each — is a bug class of its own; share the code path.
11. **Monitor drift, define retraining triggers.** Track input distributions, prediction distributions, and delayed ground truth where available. Retrain on a stated trigger (drift threshold, performance decay, schedule), not on vibes — and re-run the full leakage/slice checks on the new data each time.
12. **Evaluate slices, not just averages.** Report metrics per relevant subgroup (segment, geography, device, demographic where lawful and appropriate) and on hard/rare cases. An average that improves while a material slice collapses is a regression wearing a medal. State fairness limits honestly; no invented benchmark numbers.

## Gates — stop and get explicit approval

- Training on personal, client, or regulated data, or sending data to external GPU/ML services.
- Spending beyond the agreed GPU/compute budget, or launching a long run without a cap and checkpointing.
- Promoting a model to production, or using its outputs for decisions about people, before slice evaluation and rollback are in place.

## Verification / proof

- Baseline vs candidate on the untouched test set, same metric, same slices, with the gap stated plainly — including if there is none.
- Leakage audit: split logic, preprocessing scope, duplicate check, and feature timestamps reviewed and written down.
- Re-run from registry metadata reproduces metrics within known seed variance; checkpoint resume tested.
- Serving load test at peak shape; drift dashboard live before launch, not after the first incident.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-ai-coding | Prompting a hosted model would beat training your own |
| high-impact-data-science-hardcore | The question is causal or experimental, not predictive |
| high-impact-rag-evals | Quality depends on retrieval over documents |
| high-impact-backend-scaling | Serving throughput or latency is the constraint |
| high-impact-security | Training data or model access carries exposure risk |

## Worked example (hypothetical)

Input: churn model reports excellent accuracy in notebooks. Decision: suspect leakage — a feature encodes post-churn contact; rebuild splits by time, beat a simple baseline on held-out data, report per-slice results, and cap GPU spend before any registry promotion. Bad: tune hyperparameters on the leaked split. Output shape: ship decision and threshold, baseline, data lineage and leakage checks, tracked experiments, cost versus cap, slice table, serving and drift plan.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: scikit-learn documentation, “Common pitfalls and recommended practices” (scikit-learn.org) — data leakage, split before preprocessing, pipelines, never fit on test; PyTorch documentation, “Reproducibility” — seeds, nondeterministic algorithms and reproducibility limits across releases/platforms/devices. Books: Chip Huyen, *Designing Machine Learning Systems* (2022) — data, evaluation, deployment, monitoring and retraining decisions; Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3rd ed., 2022) — end-to-end training/evaluation workflow and baseline iteration. Papers: D. Sculley et al., “Hidden Technical Debt in Machine Learning Systems” (NeurIPS, 2015) — data dependencies, entanglement and configuration debt; Eric Breck et al., “The ML Test Score” (IEEE Big Data, 2017) — production-readiness tests for data/model/infrastructure/monitoring; Sayash Kapoor & Arvind Narayanan, “Leakage and the reproducibility crisis in machine-learning-based science” (*Patterns*, 2023) — leakage taxonomy and overoptimistic held-out results.

## Output format

```text
Decision: what the model changes, metric, threshold to ship
Baseline: rule/heuristic/pretrained result on held-out data
Data: version/hash, lineage, labelling, split logic, leakage checks
Experiments: runs tracked, best config, seed variance
Cost: GPU hours + spend vs cap, checkpoint/resume status
Result: candidate vs baseline on test, per-slice table
Serving: batch/online, latency measured, fallback, rollback version
Monitoring: drift signals, retraining trigger, ground-truth delay
Not run: slices, loads, or data conditions not yet tested
```
