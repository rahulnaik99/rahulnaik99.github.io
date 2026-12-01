# Foundation Model Life Cycle

## What it is

How a large general-purpose model is built and released. Most engineers use these models and do not build them, but the stages explain their strengths and limits.

## Diagram

```mermaid
flowchart TD
    S0["1. Data collection"]
    S1["2. Tokenisation"]
    S2["3. Pretraining"]
    S3["4. Post-training"]
    S4["5. Evaluation and safety"]
    S5["6. Release"]
    S6["7. Maintain"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S4 -.->|fix| S3
    S6 -.->|next version| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Data collection | Gather and filter very large datasets | Clean corpus |
| Tokenisation | Split text into tokens | Token dataset |
| Pretraining | Learn to predict the next token on GPU clusters | Base model |
| Post-training | Instruction tuning and preference alignment | Assistant model |
| Evaluation and safety | Benchmarks and adversarial testing | Release report |
| Release | Publish through an API or as model weights | Available model |
| Maintain | Collect feedback, version and retire | New versions |

## Easy example: how a general chat model is built

1. **Data collection:** Collect text with suitable rights, then remove duplicates and harmful content.
2. **Tokenisation:** A sentence is broken into words and word pieces.
3. **Pretraining:** The model learns grammar, facts and patterns from the text.
4. **Post-training:** People rate answers, and training favours the better ones.
5. **Evaluation and safety:** Testers try to make the model give unsafe answers.
6. **Release:** Release with documentation of intended use and limits.
7. **Maintain:** Known weaknesses guide the next version.

## Common tools

PyTorch, DeepSpeed or Megatron-LM, Hugging Face tokenizers and datasets.

## Common mistakes

- Poor data filtering
- Test data leaking into training
- Relying only on public benchmarks
- Not documenting limitations

## Recap

Data, pretraining, post-training, testing and release. A model knows nothing after its training cutoff unless you give it that information.

[Back to index](README.md)
