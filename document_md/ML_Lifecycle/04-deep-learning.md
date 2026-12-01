# Deep Learning Life Cycle

## What it is

The steps to build and run a neural network. It follows the ML life cycle, with extra attention to large data, GPUs and model size.

## Diagram

```mermaid
flowchart TD
    S0["1. Data preparation"]
    S1["2. Model selection"]
    S2["3. Training"]
    S3["4. Evaluation"]
    S4["5. Optimisation"]
    S5["6. Serving"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S3 -.->|add data| S0
    S3 -.->|retune| S2
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Data preparation | Collect, label, split and augment | Training dataset |
| Model selection | Choose an architecture or pretrained model | Starting model |
| Training | Learn weights, usually on GPUs | Checkpoints |
| Evaluation | Test on unseen data and study errors | Quality report |
| Optimisation | Reduce size and latency | Smaller model |
| Serving | Deploy and monitor | Live predictions |

## Easy example: telling cat photos from dog photos

1. **Data preparation:** Collect labelled photos; flip and crop training images to add variety.
2. **Model selection:** Start with a pretrained ResNet instead of building from zero.
3. **Training:** Replace the last layer and train it on the cat and dog photos.
4. **Evaluation:** The model confuses small dogs with cats, so add more such photos.
5. **Optimisation:** Quantise the model so it runs well on a phone, then re-test it.
6. **Serving:** The phone app labels a new photo and logs low-confidence cases.

## Common tools

PyTorch, TensorFlow, Hugging Face, Weights & Biases, ONNX Runtime.

## Common mistakes

- Training from scratch with little data
- Augmenting the test set
- Not saving checkpoints
- Skipping re-evaluation after quantisation

## Recap

Start from a pretrained model, fix errors by looking at them and shrink the model only after it is good enough.

[Back to index](README.md)
