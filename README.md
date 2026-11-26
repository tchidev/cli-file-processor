# CLI File Processor

Python command-line data ingestion pipeline that reads order records from `.csv` and `.json` files, enforces strict schema validation with Pydantic v2, and persists execution metrics into a local SQLite database.

## Tech Stack
* **Python 3.9+** (native type annotations)
* **Pydantic v2** (strict data validation, whitespace stripping, regex matching, and `extra="forbid"`)
* **SQLite3** (local relational persistence for execution summaries)

## Features & Validation Rules
* **Multi-format Ingestion:** Loads and merges raw order payloads from `records.json` and `records.csv`.
* **Schema Enforcement (`Order`):**
  * `order_id`: Positive integer (`> 0`).
  * `customer_email`: Validated via regex pattern and minimum length.
  * `amount`: Floating-point transaction value.
  * `status`: Restricted to `"paid"`, `"pending"`, or `"canceled"`.
* **Resilient Error Handling:** Logs invalid records with their `order_id` without interrupting the pipeline.
* **Audit Persistence:** Automatically initializes `database.db` and records `total_processed`, `valid_orders`, and `invalid_orders` into the `execution_summaries` table.

## Project Structure
* `main.py` — File loaders (`load_json`, `load_csv`), validation loop, and CLI summary output
* `schemas.py` — Pydantic v2 `Order` model and strict configuration rules
* `database.py` — SQLite connection factory, schema initialization, and summary persistence
* `records.csv` / `records.json` — Sample input datasets
* `requirements.txt` — Project dependencies

## How to Run
```bash
# 1. Clone the repository
git clone [https://github.com/tchidev/cli-file-processor.git](https://github.com/tchidev/cli-file-processor.git)
cd cli-file-processor

# 2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows

# 3. Install dependencies and run
pip install -r requirements.txt
python main.py
```
