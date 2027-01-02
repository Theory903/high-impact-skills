---
name: high-impact-ml-coding
source: ../skills/high-impact-ml-coding/SKILL.md
---
# high-impact-ml-coding (compact)
>NOTE full prose wins: [source](../skills/high-impact-ml-coding/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md) [fast-cheap-routing](../shared/fast-cheap-routing.md)
PURPOSE: training|fine-tuning pipelines that hold up: baseline|data versioning|leakage|split discipline|tracking|reproducibility|GPU caps|checkpointing|registry|serving|drift|slice eval.
USE: training|fine-tuning|shipping model.
NOT-FOR: LLM prompts|tools features->high-impact-ai-coding; analysis|causal->high-impact-data-science-hardcore; RAG retrieval->high-impact-rag-evals.
LIM: model not beating rule|heuristic|pretrained on held-out=cost, not asset, regardless training curve; no invented benchmark numbers.
PF: [ ] beats-baseline-by-how-much EXPECT metric+slice+decision changed, BEFORE training.
## NORMAL
1. baseline first: dumbest works (rule|heuristic|majority|last-value|off-shelf pretrained); later models judged vs it, same held-out set.
2. version data+lineage: snapshot exact data (content hash|dataset version); row origin|labelling|filters recorded; cannot rebuild dataset=>cannot debug|audit|retrain.
3. leakage hunt: target (features encode answer)|temporal (future in past rows)|preprocessing (scalers/imputers fit all data)|duplicate (near-identical across splits); fit transforms inside training fold only.
4. split discipline: split BEFORE leak-capable exploration; stratify|time|group as demanded (same user|patient|document never both sides); tune validation; test once at end; repeatedly consulted test=2nd validation with PR.
5. track every experiment: config|data version|code commit|seed|metrics|artefacts, incl failures.
6. reproducibility: pin seeds|library|CUDA|environment (lockfile|container); record hardware IF affects results; re-run to size nondeterminism; improvement distinguishable from seed noise.
7. GPU cost: estimate pre-run (dataset size|steps|hardware rate) + hard budget cap+abort condition; start small (subset|fewer epochs|smaller model) validate pipeline end-to-end; scale only small-run-proved; kill plateaued runs; sunk GPU hours!=continue reason.
8. checkpoint crash-ready: resumable (model|optimiser|step|RNG) intervals; best-by-validation separate from latest; test resume BEFORE long run depends.
9. registry: shippable model version tied data version|code|config|metrics; prod promotion explicit+reversible, previous 1 command away; never overwrite live in place.
10. serving=model part: batch vs online by latency need, not habit; end-to-end latency incl preprocessing; timeouts+fallbacks (baseline|cached prediction|honest error); load-test expected peak pre-launch; training-serving skew=bug class, share code path.
11. drift+retraining: track input|prediction distributions+delayed ground truth; retrain on stated trigger (drift threshold|performance decay|schedule), not vibes; re-run leakage|slice checks new data each time.
12. slices, not averages: per subgroup (segment|geography|device|demographic where lawful|appropriate)+hard/rare; average up + material slice collapse=regression; fairness limits honest.
## GATES
!WARN train on personal|client|regulated data OR send data external GPU/ML -> G/APPR:owner.
spend beyond agreed GPU|compute budget OR long run without cap+checkpointing -> G/APPR:owner.
promote prod OR outputs decide about people BEFORE slice eval+rollback -> G/APPR:owner.
## CHK
CHK: [ ] baseline vs candidate untouched test EXPECT same metric|slices, gap plain incl none; [ ] leakage audit EXPECT split|preprocessing scope|duplicates|feature timestamps reviewed+written; [ ] registry re-run EXPECT metrics within seed variance, resume tested; [ ] serving EXPECT peak-shape load test, drift dashboard live pre-launch.
SUP: high-impact-ai-coding=hosted prompting beats training; high-impact-data-science-hardcore=causal|experimental; high-impact-rag-evals=retrieval-dependent quality; high-impact-backend-scaling=serving throughput|latency; high-impact-security=data|model access exposure.
OUT: Decision(model changes what, metric, ship threshold); Baseline(rule|heuristic|pretrained held-out); Data(version/hash, lineage, labelling, split, leakage checks); Experiments(tracked runs, best config, seed variance); Cost(GPU hours+spend vs cap, checkpoint/resume); Result(candidate vs baseline test, per-slice table); Serving(batch/online, latency, fallback, rollback version); Monitoring(drift signals, retraining trigger, ground-truth delay); Not run(slices|loads|conditions untested).
EX: churn model excellent notebook accuracy -> suspect leakage (post-churn feature); time splits, beat baseline held-out, per-slice, GPU cap pre-registry; BAD tune on leaked split. OUT decision/threshold|baseline|lineage/leakage|experiments|cost-cap|slices|serving/drift.
SRC: SKILL.md Source map (scikit-learn pitfalls/PyTorch reproducibility > Huyen/Géron > Sculley et al./Breck et al./Kapoor-Narayanan); hierarchy shared/source-of-truth.md — verify live, cite in output.
