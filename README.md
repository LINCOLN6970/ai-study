# field-service-ai

A learning project working toward an **AI troubleshooting assistant for beverage equipment**
(fountain dispensers, coolers, vending, CO2, water treatment and the like).

## Week 1: counting faults

`count_faults.py` reads a CSV of service work orders and prints:

- how many work orders it read
- counts by `fault_type`, highest first
- counts by `equipment`, highest first
- counts by `equipment / fault_type` pairs, highest first

It uses only the Python standard library (`csv`, `sys`, `collections.Counter`, `pathlib`).

### How to run

From the project folder:

```bash
cd ~/ai-study
python3 count_faults.py                     # reads work_orders_sample.csv next to the script
python3 count_faults.py path/to/other.csv   # or any CSV with the same header
```

Expected CSV header:

```
wo_id,date,equipment,system,part,fault_type,symptom,cause,fix,minutes
```

### About the data

`work_orders_sample.csv` is **made-up practice data**. It contains no real customers, sites or work orders.

The Saturday exercises are at the bottom of `count_faults.py`.

## Roadmap

| Weeks | Focus |
|---|---|
| 1–6 | Python and engineering basics (files, CSV, functions, git, testing, project structure) |
| 7–12 | LLM application skills (prompting, APIs, retrieval, evaluation) |
| 13–20 | Building the troubleshooting assistant itself |
