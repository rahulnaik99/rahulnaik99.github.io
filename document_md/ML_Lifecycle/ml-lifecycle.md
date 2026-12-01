# Machine Learning Life Cycle

## 1. Overview

The ML life cycle is the end-to-end process of turning a business problem into a model running in production, then keeping it useful. It is **iterative**: data changes, user behaviour shifts and models degrade, so later stages feed back into earlier ones.

This guide covers classical ML with MLOps practices and is vendor-neutral.

## 2. Architecture Diagram

```mermaid
flowchart TB
    BIZ["Problem Definition<br/>goal, ML framing, success metrics"]

    subgraph SRC["Data Sources"]
        direction LR
        DB[("Databases")]
        API["APIs"]
        STREAM["Event Streams"]
        FILES["Files"]
    end

    subgraph DATA["Data Pipeline"]
        direction LR
        INGEST["Ingestion"] --> VALIDATE["Validation"] --> CLEAN["Cleaning and Labelling"] --> VERSION["Data Versioning"]
    end

    subgraph FEAT["Feature Layer"]
        direction LR
        ENG["Feature Engineering"] --> STORE[("Feature Store<br/>offline and online")]
    end

    subgraph DEV["Model Development"]
        direction LR
        BASE["Baseline"] --> TRAIN["Training"] --> TUNE["Hyperparameter Tuning"]
        TRACK["Experiment Tracking"]
        TRAIN -.-> TRACK
        TUNE -.-> TRACK
    end

    subgraph EVAL["Evaluation"]
        direction LR
        METRICS["Offline Metrics"] --> ERR["Error and Bias Analysis"] --> GATE{"Approval Gate"}
    end

    subgraph DEPLOY["Deployment"]
        direction LR
        REG[("Model Registry")] --> CICD["CI/CD Pipeline"] --> REL["Shadow or Canary Release"]
        REL --> ONLINE["Real-time Serving"]
        REL --> BATCH["Batch Scoring"]
    end

    subgraph MON["Monitoring"]
        direction LR
        OBS["Logs and Metrics"] --> DRIFT["Drift and Performance Checks"] --> ALERT["Alerts and Triggers"]
    end

    BIZ --> SRC
    SRC --> DATA
    DATA --> FEAT
    FEAT --> DEV
    DEV --> EVAL
    EVAL -->|pass| DEPLOY
    FEAT -.->|online features| DEPLOY
    DEPLOY --> MON
    MON --> LOOP{"Feedback Loop"}
    LOOP --> R1(["Retrain: go to Model Development"])
    LOOP --> R2(["New or fixed data: go to Data Pipeline"])
    LOOP --> R3(["Goal not met: go to Problem Definition"])
    EVAL -->|fail| R1
```

Solid arrows show the main flow. Dotted arrows show supporting lookups and logging. The rounded nodes show where the cycle returns; they are drawn as destinations to keep the stages in top-to-bottom order.

## 3. Problem Definition

- State the business goal and the decision the model will support.
- Check whether ML is needed; a rule or query may be enough.
- Frame the task: classification, regression, ranking, forecasting or clustering.
- Define business KPIs and the model metrics that stand in for them.
- Record constraints: latency, cost, privacy, explainability.

**Output:** problem statement with measurable success criteria.

## 4. Data

| Step | What to do |
|------|------------|
| Collection | Identify sources, access rights and refresh frequency |
| Validation | Check schema, types, ranges, nulls and duplicates |
| Exploration | Study distributions, class balance and correlations |
| Cleaning | Handle missing values and outliers |
| Labelling | Write labelling guidelines and measure annotator agreement |
| Splitting | Create train, validation and test sets; split by time for temporal data |
| Versioning | Version datasets so every model can be reproduced |

**Watch for leakage:** no feature may use information unavailable at prediction time.

**Output:** validated, versioned datasets.

## 5. Feature Engineering

- Encode categorical variables and scale numeric ones where the algorithm needs it.
- Build aggregates, time windows, lags and domain-specific features.
- Fit transformations on the training set only.
- Select features using importance scores, correlation checks or ablation.
- Share one transformation code path between training and serving to avoid **training-serving skew**.
- Use a feature store when features are reused across models or needed online.

**Output:** reproducible feature pipeline.

## 6. Model Development

1. Build a simple baseline, such as a heuristic or linear model.
2. Train candidate models, increasing complexity only when it pays off.
3. Tune hyperparameters with random or Bayesian search and cross-validation.
4. Track code version, data version, parameters, metrics and artifacts for every run.

**Output:** candidate models with logged experiments.

## 7. Evaluation

| Task | Common metrics |
|------|----------------|
| Classification | Precision, recall, F1, ROC-AUC, PR-AUC, log loss |
| Regression | MAE, RMSE, R² |
| Ranking | NDCG, MAP, MRR |
| Forecasting | MAE, MASE, MAPE (unstable near zero) |

- Compare against the baseline and the current production model.
- Analyse errors by segment, not only overall.
- Check fairness across relevant groups.
- Test robustness, latency and model size.
- Use the test set only for the final check.

**Approval gate:** promote a model only if it meets the agreed thresholds.

## 8. Deployment

- Register the model with its version, metrics, data lineage and owner.
- Automate testing, packaging and release through CI/CD.

| Serving mode | Use when |
|--------------|----------|
| Batch | Predictions can be computed on a schedule |
| Real-time | Each request needs an immediate response |
| Streaming | Predictions react to continuous events |
| Edge | The model must run on the device |

| Release strategy | How it works |
|------------------|--------------|
| Shadow | New model receives live traffic, but its output is not used |
| Canary | A small share of traffic goes to the new model first |
| A/B test | Traffic is split to compare business impact |
| Blue-green | Switch between two identical environments |

Keep a tested **rollback** path to the previous model.

## 9. Monitoring and Retraining

| Signal | Examples |
|--------|----------|
| System health | Latency, throughput, error rate, resource use |
| Data quality | Schema changes, missing values, out-of-range inputs |
| Data drift | Input distribution shifts (PSI, KS test) |
| Concept drift | Relationship between inputs and target changes |
| Model performance | Live metrics once true labels arrive |
| Business impact | KPI movement |

**Retraining triggers**

- Scheduled interval
- Performance below threshold
- Significant drift
- Enough new labelled data
- Change in business requirements

A retrained model passes through the same evaluation gate before release.

## 10. Tools and Exit Criteria

| Stage | Example tools | Exit criteria |
|-------|---------------|---------------|
| Problem definition | Design doc | Metrics and constraints agreed |
| Data | Airflow, Great Expectations, DVC | Data validated and versioned |
| Features | Pandas, Spark, Feast | Pipeline reproducible, no leakage |
| Development | scikit-learn, XGBoost, PyTorch, Optuna, MLflow | Candidate beats baseline |
| Evaluation | MLflow, SHAP, Fairlearn | Thresholds met and signed off |
| Deployment | MLflow Registry, Docker, Kubernetes, FastAPI, GitHub Actions | Release and rollback tested |
| Monitoring | Prometheus, Grafana, Evidently | Alerts and owners in place |

## 11. Example: Speech Recognition Project

**Project:** transcribe English customer support calls, including Indian accents. All targets below are illustrative.

### 11.1 Pipeline Diagram

```mermaid
flowchart TB
    AUDIO(["Call Audio"]) --> RS["Resample to 16 kHz mono"]
    RS --> VAD["Voice Activity Detection"]
    VAD --> MEL["Log-Mel Spectrogram"]
    MEL --> ASR["Fine-tuned Whisper Model"]
    ASR --> POST["Post-processing<br/>domain terms, personal data redaction"]
    POST --> OUT(["Transcript"])
    OUT --> MON["Monitoring<br/>audio quality, confidence"]
    MON --> REVIEW["Sampled Human Review"]
    REVIEW --> LABEL["Corrected Transcripts"]
    LABEL --> RETRAIN["Fine-tune and Evaluate"]
    RETRAIN --> GATE{"Passes gate?"}
    GATE -->|yes| NEW(["Register and canary release"])
    GATE -->|no| FIX(["Review data and training"])
```

### 11.2 Life Cycle Walkthrough

**Problem definition**

- Goal: searchable transcripts to reduce manual call review.
- Task: automatic speech recognition (audio to text).
- Targets: word error rate (WER) of 15% or lower; real-time latency under 2 seconds per speech segment.

**Data**

- Sources: consented call recordings, plus public datasets such as Common Voice and LibriSpeech. Check each licence.
- Write transcription guidelines for numbers, fillers, code-mixed speech and unclear audio.
- Split by speaker, so no speaker appears in both training and test sets.
- Remove or mask personal data in audio and text.

**Features and preprocessing**

- Convert audio to 16 kHz mono.
- Use voice activity detection to drop silence and cut long calls into segments of up to 30 seconds.
- Compute log-Mel spectrograms using the model's own processor.
- Augment training data only: background noise, speed changes and SpecAugment.

**Model development**

- Baseline: pretrained `openai/whisper-small`, with no fine-tuning.
- Improve: fine-tune on domain audio and compare model sizes.
- Alternative: wav2vec 2.0 with a CTC head.
- Track dataset version, parameters and WER for each run.

**Evaluation**

| Metric or slice | Illustrative gate |
|-----------------|-------------------|
| Overall WER | 15% or lower and better than production |
| Character error rate | No worse than production |
| WER by accent and noise level | No slice above 20% |
| Domain term recall | 90% or higher |
| Latency (p95) | Under 2 seconds per segment |

Normalise reference and predicted text the same way (case, punctuation, numbers) before scoring.

**Deployment**

- Real-time path for live calls; batch path for recorded calls.
- Reduce cost with quantisation or an optimised runtime such as faster-whisper, then re-evaluate.
- Run in shadow mode, move to a canary release, and keep rollback ready.

**Monitoring and retraining**

- Track noise level, silence ratio, audio duration and model confidence.
- Estimate live WER from sampled, human-corrected transcripts.
- Retrain when WER crosses the gate, new product terms appear or call conditions change.

### 11.3 Baseline Code

Install the dependencies (`ffmpeg` must also be available to decode audio files):

```bash
pip install transformers torch jiwer
```

```python
from jiwer import wer
from transformers import pipeline
from transformers.models.whisper.english_normalizer import BasicTextNormalizer

asr = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small",
    chunk_length_s=30,
)
normalize = BasicTextNormalizer()

# Replace with your own test set: (audio path, correct transcript)
samples = [
    ("audio/call_001.wav", "i would like to check my order status"),
    ("audio/call_002.wav", "please reset my account password"),
]

references, predictions = [], []
for path, reference in samples:
    result = asr(path, generate_kwargs={"language": "english", "task": "transcribe"})
    references.append(normalize(reference))
    predictions.append(normalize(result["text"]))

print(f"Baseline WER: {wer(references, predictions):.2%}")
```
