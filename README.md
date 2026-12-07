<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/trevorblue/trevorblue/main/assets/banner-dark.svg?v=1">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/trevorblue/trevorblue/main/assets/banner-light.svg?v=1">
  <img alt="Trevor Anjeyo — Data Scientist and ML Engineer. A forecast line is drawn inside a widening uncertainty band; past the point where the band is too wide to claim anything, the model abstains instead of guessing." src="https://raw.githubusercontent.com/trevorblue/trevorblue/main/assets/banner-dark.svg?v=1">
</picture>

<div align="center">
<a href="https://linkedin.com/in/trevor-vuhyah-2b4a7130a"><b>LinkedIn</b></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="mailto:kovelatech@gmail.com"><b>Email</b></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://github.com/KovelaKe"><b>Kovela</b></a>
</div>

<br>

Most machine learning optimises for being right more often. I work on the harder
half — knowing *when you are about to be wrong*, and saying so.

Four projects, one question: **can a model be honest about its own uncertainty?**
A wildlife-threat alert that abstains when evidence is thin. A language model probed
for whether it internally registers not knowing, even while it answers fluently. A
market monitor that issues `HIGH RISK` or `NO CALL` — and deliberately never an
all-clear. An early-warning service that sends a farmer one instruction, or stays quiet.

<br>

<table>
<tr><td width="50%" valign="top">

### [bluff-detector](https://github.com/trevorblue/bluff-detector)
**Does a language model know it is bluffing?**

Hidden-state probes that catch a model stating a wrong answer confidently, behind
a FastAPI gate that withholds the answer when the probe fires.

`PyTorch` `Transformers` `QLoRA` `RAG` `FastAPI` `MLflow` `DVC` `Docker`

**Verbalisation gap of 0.175 AUROC** — the internals detect its own errors far better
than the words do. A probe trained only on trivia still transfers to Kenyan questions
(0.773 → 0.731). Five pre-registered hypotheses, bootstrap CIs, McNemar tests, and
**H4 reported as not supported**.

</td><td width="50%" valign="top">

### [acumen](https://github.com/trevorblue/acumen)
**Calibrated wildlife-threat alerting, Tsavo**

MSc thesis. Fuses acoustic gunshot detection with spatial risk covariates into one
calibrated decision for ranger deployment.

`Python` `Google Earth Engine` `scikit-learn` `calibration`

Makes only the claim it can prove: **when it says 80% threat, it is right about 80%
of the time.** Where evidence is thin it abstains rather than guessing, and simulated
labels are flagged as simulated throughout.

</td></tr>
<tr><td width="50%" valign="top">

### [bedrock](https://github.com/trevorblue/bedrock)
**What really holds up the NSE rally?**

Market fragility monitor for the Nairobi Securities Exchange — depth, foreign-flow
early warning, per-stock crash risk, stress testing. Shipped as a research platform in
[rock-atlas-bedrock](https://github.com/trevorblue/rock-atlas-bedrock).

`Python` `XGBoost` `Streamlit` `TypeScript` `pytest`

**67% of listed shares would take over 20 trading days** to exit a KES 10m position;
five stocks carry 74% of value traded. Out of sample, the riskiest decile **crashed
twice as often** as average.

</td><td width="50%" valign="top">

### [mvuasmart](https://github.com/trevorblue/mvuasmart)
**Ward-level early warning on a feature phone**

Free satellite and forecast data turned into **one SMS instruction** in Kiswahili or
English, for farmers and herders without smartphones.

`Python` `remote sensing` `USSD` `calibration`

**196 wards, 10 alert types, 751 calibrated decisions a day.** The hard part is not the
forecast — it is deciding which wards get told anything at all.

</td></tr>
</table>

<br>

**Also here** —
[Credit-Scoring-Model](https://github.com/trevorblue/Credit-Scoring-Model) (SACCO scorecard: Multi-Input LSTM, ONNX, SHAP, MLflow) ·
[Credit-Card-Fraud-Detection](https://github.com/trevorblue/Credit-Card-Fraud-Detection) (imbalanced data, anti-leakage time splits, threshold optimisation) ·
[kovela-analytics](https://github.com/KovelaKe/kovela-analytics) (pharmacy dashboard and an offline AI analyst) ·
[personal-research-intelligence](https://github.com/trevorblue/personal-research-intelligence) (a research second brain, built in phases) ·
Campaign Finance Watch Tool for Transparency International Kenya — **third place, Innovate254 hackathon**

---

### How I work

**Baseline first.** A model that cannot beat "predict the average" is not a model yet.
**No leakage.** Scalers, medians and splits are fitted on training data only — time-ordered where time matters.
**Negative results reported.** H4 did not hold in bluff-detector, and the README says so.
**Limits stated with results.** Every number ships with the conditions under which it fails.
**Reproducible.** Seeded, tested, CI-checked, runnable by someone who is not me.

### Teaching

I run the **Applied Data Science & AI programme at eMobilis**, taking cohorts from first
principles — writing a gradient descent loop by hand before touching a library — through
to shipped, reviewable projects. Teaching is where I find out whether I actually understand
something. If I cannot get a student to explain it back, I did not know it well enough.

### Kovela

An early-stage, bootstrapped studio in Nairobi, co-founded with **Newel Baraka Sikuku**
(DevOps and engineering). Began in web and software development, now moving into **AI and
AI integration** — agents, production models and data products for Nairobi SMEs.

### Toolkit

**Core** &nbsp; Python · NumPy · pandas · scikit-learn
**Deep learning** &nbsp; PyTorch · Transformers · QLoRA · ONNX
**ML systems** &nbsp; MLflow · DVC · FastAPI · Docker · GitHub Actions
**Analysis** &nbsp; XGBoost · SHAP · statsmodels · bootstrap and permutation testing
**Apps and data** &nbsp; Streamlit · TypeScript / React · SQL · Google Earth Engine

---

<div align="center">
<sub><b>Open to</b> &nbsp; senior data science roles &nbsp;·&nbsp; consulting engagements &nbsp;·&nbsp; research collaboration</sub>
<br><br>
<sub>The banner above is hand-written SMIL — no CSS, no JavaScript, no generator.
Source: <a href="https://github.com/trevorblue/trevorblue/blob/main/build_svg.py">build_svg.py</a></sub>
</div>
