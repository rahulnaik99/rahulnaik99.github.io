# MLOps Life Cycle

## What it is

MLOps applies DevOps practices to machine learning so models can be built, released and maintained repeatably.

## Diagram

```mermaid
flowchart TD
    S0["1. Version"]
    S1["2. Train"]
    S2["3. Test"]
    S3["4. Deploy"]
    S4["5. Monitor"]
    S5["6. Retrain"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S2 -.->|fail| S1
    S5 -.->|new version| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Version | Track code, data and settings | Reproducible inputs |
| Train | Run an automated training pipeline | Model artifact |
| Test | Check data, code and model quality | Pass or fail |
| Deploy | Release through a pipeline | Live model |
| Monitor | Watch system health, data and accuracy | Alerts |
| Retrain | Update the model when triggered | New model version |

## Easy example: keeping a house price model up to date

1. **Version:** Save the code in Git and tag this month's house sales data.
2. **Train:** A scheduled job trains the price model.
3. **Test:** The new model must have a lower average price error than the current one.
4. **Deploy:** The model is released to a small share of price requests first.
5. **Monitor:** Prices rise across the city and the prediction error grows.
6. **Retrain:** Retrain with recent sales and run the same tests again.

## Common tools

Git, DVC, MLflow, Airflow or Kubeflow, Docker, Kubernetes, Evidently.

## Common mistakes

- Training by hand in a notebook
- Releasing a retrained model without testing it
- Monitoring server health but not predictions
- No rollback plan

## Recap

Automate the path from data to a live model, then keep watching it.

[Back to index](README.md)
