# CRISP-DM (Data Science Life Cycle)

## What it is

CRISP-DM (Cross-Industry Standard Process for Data Mining) is a six-phase method for solving a business problem with data. You often move back and forth between phases.

## Diagram

```mermaid
flowchart TD
    S0["1. Business understanding"]
    S1["2. Data understanding"]
    S2["3. Data preparation"]
    S3["4. Modeling"]
    S4["5. Evaluation"]
    S5["6. Deployment"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S1 -.->|unclear goal| S0
    S3 -.->|fix data| S2
    S4 -.->|goal not met| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Business understanding | Define the goal and success measure | Project goal |
| Data understanding | Collect and explore data | Data findings |
| Data preparation | Clean, join and create features | Final dataset |
| Modeling | Train and compare models | Candidate model |
| Evaluation | Check results against the business goal | Go or no-go decision |
| Deployment | Put results into use | Working solution |

## Easy example: predicting which customers will leave a mobile plan

1. **Business understanding:** The company wants fewer customers to cancel. Goal: find likely leavers a month early.
2. **Data understanding:** Look at bills, call drops and complaints. Customers with many complaints leave more often.
3. **Data preparation:** Combine the tables and add 'complaints in the last 90 days'.
4. **Modeling:** Try logistic regression, then a tree-based model.
5. **Evaluation:** Check how many real leavers appear in the top-risk list the team can contact.
6. **Deployment:** Each week the support team gets a list of at-risk customers to call.

## Common tools

Python or R, SQL, pandas, scikit-learn, Jupyter.

## Common mistakes

- Starting with modeling before the goal is clear
- Judging success by accuracy alone when few customers leave
- Using data that is only known after a customer has left

## Recap

Understand the problem, understand the data, then model. Go back whenever a later phase exposes a gap.

[Back to index](README.md)
