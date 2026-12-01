# LLMOps Life Cycle

## What it is

Practices for building and running applications that use large language models.

## Diagram

```mermaid
flowchart TD
    S0["1. Model selection"]
    S1["2. Prompting"]
    S2["3. Evaluation"]
    S3["4. Guardrails"]
    S4["5. Deployment"]
    S5["6. Tracing and cost"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S2 -.->|improve| S1
    S5 -.->|new test cases| S2
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Model selection | Compare quality, cost, speed and privacy | Chosen model |
| Prompting | Write and version instructions | Prompt version |
| Evaluation | Score outputs on a test set | Eval results |
| Guardrails | Filter unsafe input and output | Safety rules |
| Deployment | Release the application | Live service |
| Tracing and cost | Monitor calls, quality, latency and spend | Dashboards and feedback |

## Easy example: an email summariser

1. **Model selection:** Test two models on 30 sample emails.
2. **Prompting:** Ask for three bullet points and any action items.
3. **Evaluation:** Check that summaries keep dates and names correct.
4. **Guardrails:** Mask phone numbers and ignore instructions hidden inside emails.
5. **Deployment:** Add a 'Summarise' button for a small group first.
6. **Tracing and cost:** Users mark bad summaries; add those cases to the test set.

## Common tools

Langfuse, LangSmith, promptfoo, Ragas, an LLM gateway such as LiteLLM.

## Common mistakes

- Judging quality from a few manual tries
- Not versioning prompts and models
- No limit on token spend
- Trusting text from users or documents as instructions

## Recap

Choose, prompt, evaluate, protect, release and observe. Real failures become new test cases.

[Back to index](README.md)
