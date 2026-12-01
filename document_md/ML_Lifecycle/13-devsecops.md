# DevSecOps Life Cycle

## What it is

DevOps with security built into every stage and shared by the whole team.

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
    S3 -.->|fix| S1
    S7 -.->|lessons| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Plan | Identify threats | Security requirements |
| Code | Follow secure coding and scan for secrets | Safer code |
| Build | Scan dependencies and images | Vulnerability report |
| Test | Run static and dynamic security tests | Findings |
| Release | Apply security gates and sign artifacts | Approved release |
| Deploy | Use secure configuration | Hardened environment |
| Operate | Patch and manage access | Maintained system |
| Monitor | Detect and respond to incidents | Alerts and lessons |

## Easy example: adding security checks to the food ordering app pipeline

1. **Plan:** Ask who could view another customer's orders.
2. **Code:** A scan blocks an API key committed by mistake.
3. **Build:** A library with a known flaw is upgraded.
4. **Test:** A test confirms users can only open their own orders.
5. **Release:** Critical findings stop the release.
6. **Deploy:** Secrets come from a vault and access is limited.
7. **Operate:** Servers receive security updates.
8. **Monitor:** Many failed logins raise an alert and update the threat list.

## Common tools

CodeQL or Semgrep, Gitleaks, Trivy, OWASP ZAP, Vault.

## Common mistakes

- Checking security only before release
- Too many alerts with no owner
- Secrets stored in code
- Never reviewing access rights

## Recap

Find security problems early, automate the checks and assign an owner to each finding.

[Back to index](README.md)
