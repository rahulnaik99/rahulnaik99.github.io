# GenAI Project Life Cycle

## What it is

The end-to-end path of an application built on a generative model, from idea to operation.

## Diagram

```mermaid
flowchart TD
    S0["1. Scope"]
    S1["2. Model selection"]
    S2["3. Adapt"]
    S3["4. Evaluate"]
    S4["5. Deploy"]
    S5["6. Monitor"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S3 -.->|improve| S2
    S5 -.->|new test cases| S3
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Scope | Define the use case, users, risks and success measure | Project brief |
| Model selection | Compare models on quality, cost, speed and privacy | Chosen model |
| Adapt | Add prompting, then RAG or fine-tuning if needed | Working prototype |
| Evaluate | Test quality and safety | Eval report |
| Deploy | Release with guardrails | Live application |
| Monitor | Track quality, cost and feedback | New test cases |

## Easy example: a customer support chatbot

1. **Scope:** Goal: answer common order questions and hand hard ones to a person.
2. **Model selection:** Try two models on 50 real, anonymised questions.
3. **Adapt:** Write the instructions and connect the return policy through RAG.
4. **Evaluate:** Check answers are correct, polite and based on the policy.
5. **Deploy:** Show the bot to a small share of visitors.
6. **Monitor:** Wrong answers are reviewed and added to the tests.

## Common tools

A model API or local model, LangChain or LangGraph, a vector database, Langfuse.

## Common mistakes

- Picking a model before defining success
- Fine-tuning before trying simpler options
- No route to a human
- Releasing without an evaluation set

## Recap

Start small, measure, and add complexity only when the measurements call for it.

[Back to index](README.md)
