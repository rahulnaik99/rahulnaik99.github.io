# LLM Evaluation Life Cycle

## What it is

A repeatable way to measure whether a model or application gives good and safe results.

## Diagram

```mermaid
flowchart TD
    S0["1. Define criteria"]
    S1["2. Build test set"]
    S2["3. Choose scorers"]
    S3["4. Calibrate"]
    S4["5. Run and compare"]
    S5["6. Gate"]
    S6["7. Online feedback"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S3 -.->|adjust| S2
    S6 -.->|new cases| S1
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Define criteria | Decide what a good answer means | Scoring rubric |
| Build test set | Collect typical, hard and unsafe inputs | Evaluation dataset |
| Choose scorers | Use code checks, human review or a model as judge | Scoring method |
| Calibrate | Compare automated scores with human scores | Trusted scorer |
| Run and compare | Score each new version | Results |
| Gate | Pass or block the release | Decision |
| Online feedback | Sample real traffic | New cases |

## Easy example: scoring chatbot answers

1. **Define criteria:** Correct, based on the policy, polite and short.
2. **Build test set:** Write 50 questions with expected facts.
3. **Choose scorers:** Code checks length; a judge model checks correctness.
4. **Calibrate:** A person scores 20 answers and the judge instructions are corrected.
5. **Run and compare:** Version B is more accurate but too long.
6. **Gate:** Release only if accuracy improves and no safety test fails.
7. **Online feedback:** A confusing question from a user joins the test set.

## Common tools

promptfoo, Ragas, DeepEval, Langfuse, LangSmith.

## Common mistakes

- Only testing easy questions
- Trusting a judge model without checking it
- One average score that hides failures
- Never updating the test set

## Recap

Define good, test it the same way every time and keep adding real failures.

[Back to index](README.md)
