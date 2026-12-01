# DevOps and CI/CD Life Cycle

## What it is

A continuous loop that joins development and operations. Continuous integration (CI) builds and tests each change; continuous delivery or deployment (CD) releases it.

## Diagram

```mermaid
flowchart TD
    S0["1. Plan"]
    S1["2. Code"]
    S2["3. Build"]
    S3["4. Test"]
    S4["5. Release"]
    S5["6. Deploy"]
    S6["7. Operate"]
    S7["8. Monitor"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S3 -.->|fail| S1
    S7 -.->|feedback| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Plan | Choose the next change | Task |
| Code | Write and review changes | Merged code |
| Build | Package the application | Build artifact |
| Test | Run automated tests | Test results |
| Release | Approve a version | Release candidate |
| Deploy | Put it into production | Running version |
| Operate | Keep the service running | Stable service |
| Monitor | Measure health and usage | Feedback |

## Easy example: releasing a change to a food ordering app

1. **Plan:** Add a 'repeat last order' button.
2. **Code:** A developer opens a pull request and a teammate reviews it.
3. **Build:** The pipeline creates a container image.
4. **Test:** Check that the repeated order has the same items.
5. **Release:** Tag the version.
6. **Deploy:** Roll out to a few servers first.
7. **Operate:** Scale up during dinner hours.
8. **Monitor:** Errors and button usage feed the next plan.

## Common tools

Git, GitHub Actions or Jenkins, Docker, Kubernetes, Terraform, Prometheus, Grafana.

## Common mistakes

- Large, rare releases
- Manual deployment steps
- Ignoring unreliable tests
- No rollback

## Recap

Ship small changes often, automate the checks and learn from production.

[Back to index](README.md)
