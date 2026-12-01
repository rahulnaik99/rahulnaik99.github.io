# Data Engineering Life Cycle

## What it is

The path data takes from where it is created to where it is used. The goal is reliable, usable data.

## Diagram

```mermaid
flowchart TD
    S0["1. Generation"]
    S1["2. Ingestion"]
    S2["3. Storage"]
    S3["4. Transformation"]
    S4["5. Serving"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Generation | Source systems create data | Raw records |
| Ingestion | Move data from sources, in batches or streams | Landed data |
| Storage | Keep data in a database, lake or warehouse | Stored data |
| Transformation | Clean, join and aggregate | Modelled tables |
| Serving | Deliver data to reports, apps and models | Dashboard or API |

## Easy example: a daily sales report for a grocery shop

1. **Generation:** The billing counter records every sale.
2. **Ingestion:** Each night the day's sales are copied from the billing system.
3. **Storage:** Raw files are saved in folders named by date.
4. **Transformation:** Remove duplicate bills and total the sales per product.
5. **Serving:** The owner sees top-selling items every morning.

## Common tools

SQL, Python, Apache Airflow, Apache Spark, Apache Kafka, dbt, warehouses such as BigQuery or Snowflake.

## Common mistakes

- No data quality checks
- Jobs that create duplicates when run again
- No alert when a pipeline fails
- Ignoring security and privacy until the end

## Recap

Get data in, keep it safe, make it clean and hand it to the people or systems that need it. Security, orchestration and data quality apply at every stage.

[Back to index](README.md)
