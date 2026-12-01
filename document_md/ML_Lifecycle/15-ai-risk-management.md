# AI Risk Management (NIST AI RMF)

## What it is

A voluntary framework from the US National Institute of Standards and Technology (NIST) with four functions. Govern applies across the other three, and the work is ongoing.

## Diagram

```mermaid
flowchart TD
    GOV["Govern: policies, roles, accountability"]
    MAP["Map: context and risks"] --> MEA["Measure: assess risks"] --> MAN["Manage: act on risks"]
    MAN -.->|keep reviewing| MAP
    GOV -.-> MAP
    GOV -.-> MEA
    GOV -.-> MAN
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Govern | Set rules, owners and accountability | Policy and roles |
| Map | Understand use, affected people and risks | Risk list |
| Measure | Test and track those risks | Risk measurements |
| Manage | Prioritise and reduce risks | Actions |

## Easy example: a resume screening tool

1. **Govern:** A named person owns the tool, and a recruiter makes the final decision.
2. **Map:** The tool might unfairly rank some groups of applicants lower.
3. **Measure:** Compare selection rates across groups and review wrong rejections.
4. **Manage:** Remove problem inputs, add human review or stop using the tool.

## Common tools

NIST AI RMF Playbook, Fairlearn, model cards, a risk register.

## Common mistakes

- Treating it as a one-time checklist
- No clear owner
- Testing overall accuracy only
- Ignoring the people affected

## Recap

Assign responsibility, find the risks, measure them and act, then repeat. Check which laws apply to your use case.

[Back to index](README.md)
