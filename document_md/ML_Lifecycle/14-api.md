# API Life Cycle

## What it is

The stages an API goes through, from first design to retirement.

## Diagram

```mermaid
flowchart TD
    S0["1. Design"]
    S1["2. Build"]
    S2["3. Test"]
    S3["4. Publish"]
    S4["5. Monitor"]
    S5["6. Version"]
    S6["7. Retire"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S2 -.->|fail| S1
    S5 -.->|redesign| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Design | Define endpoints, inputs and errors | API contract |
| Build | Implement the contract | Working API |
| Test | Check behaviour, load and security | Test results |
| Publish | Release with documentation and access control | Live API |
| Monitor | Track errors, latency and usage | Metrics |
| Version | Introduce changes safely | New version |
| Retire | Deprecate and shut down | Removed version |

## Easy example: a weather API

1. **Design:** GET /weather?city=Mysuru returns temperature and conditions.
2. **Build:** Write the service that reads weather data.
3. **Test:** An unknown city returns a clear 404 error.
4. **Publish:** Developers get a key and a usage guide.
5. **Monitor:** Traffic spikes in the rainy season, so add caching.
6. **Version:** Version 2 changes the response format; version 1 keeps working.
7. **Retire:** Announce a date, help users move, then switch off version 1.

## Common tools

OpenAPI (Swagger), FastAPI or Spring Boot, Postman, an API gateway.

## Common mistakes

- Breaking existing users without a new version
- Poor error messages
- No rate limits
- Removing a version without notice

## Recap

An API is a promise to its users. Design it first and change it carefully.

[Back to index](README.md)
