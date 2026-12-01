# Model Governance Life Cycle

## What it is

Controls that record which models exist, who approved them, how they perform and when they are retired.

## Diagram

```mermaid
flowchart TD
    S0["1. Register"]
    S1["2. Validate"]
    S2["3. Approve"]
    S3["4. Deploy"]
    S4["5. Audit"]
    S5["6. Retire"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S1 -.->|rejected| S0
    S4 -.->|revalidate| S1
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Register | Record purpose, owner, data and version | Inventory entry |
| Validate | Independently test the model | Validation report |
| Approve | Accept or reject for use | Signed decision |
| Deploy | Release only the approved version | Controlled release |
| Audit | Review performance, usage and compliance | Audit record |
| Retire | Withdraw and archive | Archived model |

## Easy example: a loan approval model

1. **Register:** Add the model, its owner and training data to the registry.
2. **Validate:** A separate reviewer checks accuracy, fairness and explanations.
3. **Approve:** The risk team approves it with conditions.
4. **Deploy:** The pipeline accepts only the approved version.
5. **Audit:** A periodic review checks rejected applications and decision logs.
6. **Retire:** A better model replaces it; old records are kept as policy requires.

## Common tools

MLflow Model Registry, model cards, approval workflows, audit logs.

## Common mistakes

- Models in use that are not in the inventory
- Builders approving their own work
- Missing decision logs
- No retirement plan

## Recap

At any time you should be able to say which model made a decision, who approved it and why.

[Back to index](README.md)
