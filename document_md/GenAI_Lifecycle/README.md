# GenAI Life Cycles

## How they connect

```mermaid
flowchart TD
    FM["Foundation Model"] --> PROJ["GenAI Project"]
    PROJ --> PR["Prompt"] --> CTX["Context Engineering"]
    EMB["Embeddings and Vector DB"] --> RAG["RAG"] --> CTX
    FT["Fine-Tuning"] --> PROJ
    SYN["Synthetic Data"] --> FT
    SYN --> EV["LLM Evaluation"]
    CTX --> AG["AI Agent"] --> MA["Multi-Agent"]
    MCP["MCP Server"] --> AG
    MA --> EV
    EV --> SAFE["Guardrails and Safety"] --> OPS["LLMOps"]
    OPS -.->|feedback| PROJ
```

The diagram shows typical relationships. Not every project needs every part.

## Index

| # | Life cycle | Easy example |
|---|------------|--------------|
| 1 | [GenAI Project Life Cycle](01-genai-project.md) | A customer support chatbot |
| 2 | [Foundation Model Life Cycle](02-foundation-model.md) | How a general chat model is built |
| 3 | [LLM Evaluation Life Cycle](03-llm-evaluation.md) | Scoring chatbot answers |
| 4 | [Guardrails and Safety Life Cycle](04-guardrails-safety.md) | Blocking prompt injection and personal data leaks |
| 5 | [Multi-Agent System Life Cycle](05-multi-agent.md) | Planner, researcher and writer agents creating a report |
| 6 | [MCP Server Life Cycle](06-mcp-server.md) | A tool server that returns order status |
| 7 | [Context Engineering Life Cycle](07-context-engineering.md) | Deciding what a coding assistant sees in each request |
| 8 | [Embeddings and Vector Database Life Cycle](08-embeddings-vector-db.md) | Searching a product catalogue by meaning |
| 9 | [Synthetic Data Life Cycle](09-synthetic-data.md) | Generating test support tickets |
| 10 | [LLMOps Life Cycle](10-llmops.md) | An email summariser |
| 11 | [RAG Life Cycle](11-rag.md) | Answering questions from a company leave policy |
| 12 | [LLM Fine-Tuning Life Cycle](12-llm-fine-tuning.md) | Sorting support tickets |
| 13 | [Prompt Life Cycle](13-prompt.md) | Improving a product description prompt |
| 14 | [AI Agent Life Cycle](14-ai-agent.md) | A travel booking assistant |

## Learning order

1. [GenAI project](01-genai-project.md), [Prompt](13-prompt.md), [Context engineering](07-context-engineering.md)
2. [Embeddings](08-embeddings-vector-db.md), [RAG](11-rag.md)
3. [AI agent](14-ai-agent.md), [MCP server](06-mcp-server.md), [Multi-agent](05-multi-agent.md)
4. [Evaluation](03-llm-evaluation.md), [Guardrails](04-guardrails-safety.md), [LLMOps](10-llmops.md)
5. [Synthetic data](09-synthetic-data.md), [Fine-tuning](12-llm-fine-tuning.md), [Foundation model](02-foundation-model.md)
