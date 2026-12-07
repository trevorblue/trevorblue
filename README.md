<div align="center">

# Trevor Anjeyo

### Data Scientist · ML Engineer

**I build models that know when they don't know.**

Calibrated, abstaining systems for African data — where the series are short,
the ground truth is contested, and a confident wrong answer costs more than no answer.

Nairobi, Kenya &nbsp;·&nbsp; MSc Data Science &nbsp;·&nbsp; Co-founder, [Kovela](https://github.com/KovelaKe)

[LinkedIn](https://linkedin.com/in/trevor-vuhyah-2b4a7130a) &nbsp;·&nbsp; [Email](mailto:kovelatech@gmail.com)

</div>

---

## The thread

Four projects, one question: **can a model be honest about its own uncertainty?**

A wildlife-threat alert that abstains when the evidence is thin. A language model probed
for whether it internally registers not knowing, even while it answers fluently. A market
monitor that issues `HIGH RISK` or `NO CALL` — and deliberately never an all-clear. An
early-warning service that sends a farmer one instruction, or stays quiet.

Most ML work optimises for being right more often. I work on the harder half: knowing
*when you're about to be wrong*, and saying so.

---

## Selected work

### 🧠 [bluff-detector](https://github.com/trevorblue/bluff-detector) — does an LLM know it's bluffing?
Hidden-state probes that catch a language model stating a wrong answer confidently,
and a FastAPI gate that withholds the answer when the probe fires.

`PyTorch` · `Transformers` · `QLoRA` · `RAG` · `FastAPI` · `MLflow` · `DVC` · `Docker`

→ **Verbalisation gap of 0.175 AUROC** — the model's internals detect its own errors far
better than its words do. A probe trained only on trivia still transfers to Kenyan
questions (**AUROC 0.773 → 0.731**). Five pre-registered hypotheses, bootstrap CIs and
McNemar tests — **with H4 reported as *not* supported.**

---

### 📉 [bedrock](https://github.com/trevorblue/bedrock) — what really holds up the NSE rally?
Market fragility monitor for the Nairobi Securities Exchange: depth, foreign-flow early
warning, per-stock crash risk and stress testing, behind a Streamlit dashboard.
Also shipped as a full research platform in
**[rock-atlas-bedrock](https://github.com/trevorblue/rock-atlas-bedrock)** — eight analyst
workspaces in TypeScript/React running on this engine.

`Python` · `XGBoost` · `pandas` · `Streamlit` · `TypeScript` · `pytest`

→ **67% of listed shares would take over 20 trading days** to exit a KES 10m position,
and five stocks carry 74% of value traded. Out of sample, the decile ranked riskiest each
month **crashed twice as often** as average. Signals are `HIGH RISK` or `NO CALL` — never
a false all-clear.

---

### 🦏 [ACUMEN](https://github.com/trevorblue/acumen) — calibrated wildlife-threat alerting for Tsavo
MSc thesis. Fuses acoustic gunshot detection with spatial risk covariates into a single
calibrated decision for ranger deployment in the Tsavo ecosystem.

`Python` · `Google Earth Engine` · `scikit-learn` · `probability calibration`

→ Makes the narrow claim it can actually prove: **when it says 80% threat, it is right
about 80% of the time.** Where evidence is thin it abstains rather than guessing, and
simulated labels are flagged as simulated throughout.

---

### 🌾 [MvuaSmart](https://github.com/trevorblue/mvuasmart) — ward-level early warning on a feature phone
Free satellite and forecast data turned into **one SMS instruction** in Kiswahili or
English, for Kenyan farmers and herders without smartphones.

`Python` · `remote sensing` · `SMS delivery` · `calibration`

→ **196 wards, 10 alert types, 751 calibrated decisions a day.** The hard part isn't the
forecast — it's deciding which wards get told anything at all.

---

## Also here

[**Credit-Scoring-Model**](https://github.com/trevorblue/Credit-Scoring-Model) — hybrid ML/DL scorecard for SACCOs: Multi-Input LSTM, ONNX inference, SHAP explainability, MLflow tracking.
[**Credit-Card-Fraud-Detection**](https://github.com/trevorblue/Credit-Card-Fraud-Detection) — imbalanced-data pipeline with anti-leakage time splits and threshold optimisation; LR / RF / XGBoost / autoencoders compared.
[**SAFIRI-APP**](https://github.com/trevorblue/SAFIRI-APP) — group trip planner PWA for East Africa, built around KES and M-Pesa.
[**kovela-analytics**](https://github.com/KovelaKe/kovela-analytics) — pharmacy dashboard and *Ask Kovela*, a private offline AI analyst.
[**personal-research-intelligence**](https://github.com/trevorblue/personal-research-intelligence) — a research second brain built in phases: n8n → RAG → agent → production → fine-tuning.
**Campaign Finance Watch Tool** — LLM agent tool for Transparency International Kenya; **third place, Innovate254 hackathon**.

---

## Teaching

I run the **Applied Data Science & AI programme at eMobilis Technology Training Institute**,
taking cohorts from first principles — writing a gradient descent loop by hand before
touching a library — through to shipped, reviewable projects.

Teaching is where I test whether I actually understand something. If I can't get a student
to explain it back, I didn't know it well enough.

---

## Kovela

An early-stage, bootstrapped studio in Nairobi, co-founded with
**Newel Baraka Sikuku** (DevOps and engineering).

Kovela began in web and software development and is moving into **AI and AI integration** —
done-for-you agents, production models and data products for Nairobi SMEs. Our AI work so
far includes the **Campaign Finance Watch Tool** for Transparency International Kenya,
which placed third at the Innovate254 hackathon.

---

## How I work

- **Baseline first.** A model that can't beat "predict the average" isn't a model yet.
- **No leakage.** Scalers, medians and splits are fitted on training data only — time-ordered where time matters.
- **Negative results reported.** H4 didn't hold in bluff-detector, and the README says so.
- **Limits stated with results.** Every number ships with the conditions under which it fails.
- **Reproducible.** Seeded, tested, CI-checked, runnable by someone who isn't me.

---

## Toolkit

**Core** &nbsp;&nbsp; Python · NumPy · pandas · scikit-learn · Jupyter
**Deep learning** &nbsp;&nbsp; PyTorch · Transformers · QLoRA · ONNX
**ML systems** &nbsp;&nbsp; MLflow · DVC · FastAPI · Docker · GitHub Actions
**Analysis** &nbsp;&nbsp; XGBoost · SHAP · statsmodels · bootstrap & permutation testing
**Apps & data** &nbsp;&nbsp; Streamlit · TypeScript / React · SQL · Google Earth Engine

---

<div align="center">

**Open to** senior data science roles · consulting engagements · research collaboration

[LinkedIn](https://linkedin.com/in/trevor-vuhyah-2b4a7130a) &nbsp;·&nbsp; [Email](mailto:kovelatech@gmail.com) &nbsp;·&nbsp; [Kovela](https://github.com/KovelaKe)

</div>
