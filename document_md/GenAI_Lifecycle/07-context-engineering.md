# Context Engineering Life Cycle

## What it is

Deciding what information goes into each model request. The context window is limited, so choose what the model needs.

## Diagram

```mermaid
flowchart TD
    S0["1. Identify needs"]
    S1["2. Select sources"]
    S2["3. Retrieve and filter"]
    S3["4. Compose"]
    S4["5. Compress"]
    S5["6. Evaluate"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 -.->|adjust| S1
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Identify needs | List what the task requires | Context requirements |
| Select sources | Choose instructions, documents, memory and tools | Source list |
| Retrieve and filter | Pick only relevant parts | Candidate context |
| Compose | Order and format within a token budget | Model request |
| Compress | Summarise or drop old content | Smaller context |
| Evaluate | Measure quality, tokens and cost | Results |

## Easy example: deciding what a coding assistant sees in each request

1. **Identify needs:** To fix a bug it needs the error, related files and project rules.
2. **Select sources:** Code search, a rules file and recent messages.
3. **Retrieve and filter:** Fetch the failing function and its test, not the whole project.
4. **Compose:** Rules first, then code, then the question.
5. **Compress:** Replace a long chat history with key decisions.
6. **Evaluate:** The fix fails because a config file was missing, so improve retrieval.

## Common tools

LangGraph state and memory, retrieval libraries, tokenisers, tracing tools.

## Common mistakes

- Sending everything
- Keeping outdated information
- Dropping an important detail while summarising
- Not inspecting the actual request

## Recap

Give the model the right information at the right time, and no more than it needs.

[Back to index](README.md)
