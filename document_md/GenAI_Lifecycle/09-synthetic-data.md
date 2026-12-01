# Synthetic Data Life Cycle

## What it is

Creating artificial data for testing, evaluation or training when real data is scarce or sensitive.

## Diagram

```mermaid
flowchart TD
    S0["1. Define need"]
    S1["2. Create seeds"]
    S2["3. Generate"]
    S3["4. Validate"]
    S4["5. Privacy and bias check"]
    S5["6. Use and track"]
    S6["7. Review"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S3 -.->|regenerate| S2
    S6 -.->|new gaps| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Define need | State purpose, format and coverage | Data specification |
| Create seeds | Prepare examples and rules | Seed set |
| Generate | Produce data with a model or rules | Raw data |
| Validate | Check format, accuracy and duplicates | Clean data |
| Privacy and bias check | Look for leaked or skewed data | Approved data |
| Use and track | Label as synthetic and version | Released dataset |
| Review | Compare with real behaviour | Improvements |

## Easy example: generating test support tickets

1. **Define need:** 200 tickets across Billing, Login and Delivery.
2. **Create seeds:** Write a few made-up tickets for each category.
3. **Generate:** Ask for varied tone, length and spelling mistakes.
4. **Validate:** Remove repeated and wrongly labelled tickets.
5. **Privacy and bias check:** Confirm no real customer details appear.
6. **Use and track:** Use it to test ticket routing.
7. **Review:** Real tickets mix languages, so add such cases.

## Common tools

A language model, Faker, Pydantic for format checks, DVC.

## Common mistakes

- Assuming synthetic data is automatically private
- Little variety
- Not labelling it as synthetic
- Evaluating only on synthetic data

## Recap

Generate with a purpose, validate everything and compare against reality.

[Back to index](README.md)
