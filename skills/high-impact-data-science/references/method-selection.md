# Data science problem, method and library dictionary

Select by question, data structure, assumptions, latency, resources and evaluation. Libraries are candidates, verify official target-version docs, support, compatibility and license. No automatic dependencies.

| Problem / type | Start with | Escalate only if justified / evaluate |
|---|---|---|
| Data extraction/join/aggregation | SQL, database views, bounded queries | DuckDB for local analytical workloads, Polars/pandas for in-memory, Spark/distributed only measured volume/cluster need |
| Numerical computation | NumPy/native/vectorized operations | SciPy for specialized algorithms, avoid naive Python loops where measured |
| EDA/quality | SQL/pandas/Polars descriptive profiling | Schema tools (Pandera/Great Expectations) for repeatable contracts; validate actual features |
| Missing data | Missingness pattern and domain rationale | Imputation fit on train, sensitivity analysis; missing not necessarily zero |
| Outliers | Inspect cause, robust stats, domain thresholds | Robust models/transforms if justified; no arbitrary deletion |
| Distribution / uncertainty | Summary, visualization, appropriate interval/bootstrap | Respect sampling dependence; report assumptions |
| Compare groups | Effect size, confidence interval, appropriate test | t/nonparametric/proportion/paired methods as assumptions suit, adjust multiple comparisons |
| A/B experiment | Randomized design, power/MDE, predefined metric | Sequential testing only valid method, assignment/unit integrity, guardrails |
| Causal question | Randomization when feasible, causal DAG and identification | Matching/weighting, DiD, IV, RDD, causal ML only with defensible assumptions and diagnostics |
| Regression | Mean/median baseline, linear/regularized regression | Tree boosting, nonlinear models if held-out gain; MAE/RMSE and error slices |
| Binary/multiclass classification | Majority/prior and logistic baseline | Trees/boosting/calibrated models, appropriate precision/recall/F1/PR-AUC/cost; imbalance and thresholds |
| Ranking/retrieval | Heuristic/BM25 baseline | Learning-to-rank, embeddings/hybrid; relevance labels, Recall@k/MRR/NDCG appropriately |
| Clustering | Domain features, scaled distances | k-means/GMM/DBSCAN/hierarchical by shape; internal scores and stability/domain value |
| Dimensionality reduction | Feature review/PCA | UMAP/t-SNE for exploratory structure not proof of clusters; validate downstream |
| Time series forecasting | Naive/seasonal naive | ETS/ARIMA, regressors/boosting, hierarchical or neural when data/gain; rolling origin, horizon metrics |
| Anomaly detection | Domain rules, robust thresholds | Isolation forest/one-class, reconstruction only if needed; event costs, false positives |
| Recommendation | Popularity/recency baseline | Collaborative filtering, matrix factorization, content/hybrid; feedback and exposure bias |
| NLP | Rules/TF-IDF and classical baseline | Transformers if semantic needs and evidence, task metric and held-out domains |
| Vision/audio | Existing signal-processing or pretrained baseline | Deep learning only with data/compute/privacy and validation; evaluate slices |
| LLM extraction | Schema/rules/small model baseline | LLM structured outputs with validation/evidence, cost/latency, failure handling; human review for risk |
| RAG | Search/BM25 or existing data retrieval | Vector/hybrid and rerank when retrieval evaluation shows need; measure retrieval + grounded answer; no hallucination claims |
| Generative AI evaluation | Real task rubric, groundedness and failure set | Human blinded review, calibrated judge with agreement/limits; protection against prompt injection and leakage |
| Simulation | Explicit assumptions, analytical/simple Monte Carlo | Sensitivity and validation; intervals not certainty |
| Optimization | Greedy/rules or known exact algorithm under constraints | SciPy/OR-Tools mixed integer/solver when objective and constraints justify; feasibility, optimality gap |
| Interpretability | Coefficients, residuals, permutation and domain slices | SHAP/partial dependence with assumptions, not causal attribution |
| ML implementation | scikit-learn pipelines | XGBoost/LightGBM/CatBoost, PyTorch/TensorFlow according to actual problem/team/serving constraints |
| Time series tooling | pandas/Statsmodels/existing tooling | Specialized libraries if forecast hierarchy/operations need it |
| Visualization | matplotlib/seaborn/native charts; appropriate tables | Plotly/Altair interactive if user needs; avoid misleading scale |
| Experiment tracking | Reproducible config, version, structured logs | MLflow/W&B or approved system if runs/team lifecycle justify; privacy/cost |
| Orchestration | Script, job or existing scheduler | Airflow/Prefect/Dagster when dependencies/retries/observability justify; no unnecessary platform |
| Serving | Batch output or simple API | Dedicated serving/GPU/feature store only real latency, consistency and scale need |

## Selection rule

Prefer simplest baseline meeting acceptance; report why alternatives fail prerequisites or cost more. Metrics reflect objective: avoid accuracy for imbalance; distinguish score discrimination, calibration and decision threshold. Forecast use time ordering and horizon/scale-aware errors; evaluate actual cost not only average. For regression keep units, residuals and uncertainty. For ML compare data slices, avoid leakage and tune only validation. For scientific claims explicitly state assumptions and method validity.
