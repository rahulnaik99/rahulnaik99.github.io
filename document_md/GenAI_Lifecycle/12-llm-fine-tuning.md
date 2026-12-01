# LLM Fine-Tuning Life Cycle

## What it is

Further training of an existing language model on your own examples so it performs a task more consistently. Try prompting and RAG first.

## Diagram

```mermaid
flowchart TD
    S0["1. Dataset curation"]
    S1["2. Fine-tune"]
    S2["3. Align"]
    S3["4. Evaluate"]
    S4["5. Serve"]
    S5["6. Feedback"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S3 -.->|improve data| S0
    S5 -.->|corrections| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Dataset curation | Collect and clean input and output examples | Train and test sets |
| Fine-tune | Train, often with LoRA adapters | Tuned model |
| Align | Adjust behaviour using preferences or rules (optional) | Better behaviour |
| Evaluate | Compare with the base model on unseen data | Comparison report |
| Serve | Deploy the model | Endpoint |
| Feedback | Collect corrections | New examples |

## Easy example: sorting support tickets

1. **Dataset curation:** Gather tickets labelled Billing, Login or Delivery.
2. **Fine-tune:** Train a small model on the labelled tickets.
3. **Align:** Teach it to answer 'Other' when no category fits.
4. **Evaluate:** Compare category accuracy on tickets it never saw.
5. **Serve:** New tickets are routed to the right team.
6. **Feedback:** Agents fix wrong labels, which go into the next dataset.

## Common tools

Hugging Face Transformers, PEFT, TRL, Unsloth, vLLM.

## Common mistakes

- Too few or inconsistent examples
- Test examples that also appear in training
- No comparison with a good prompt
- Putting private data into training

## Recap

Data quality matters most. Keep the tuned model only if it beats the simpler option.

[Back to index](README.md)
