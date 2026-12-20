# Housing Maintenance – Data Engineering ETL Project

A Python ETL pipeline for processing housing maintenance requests. It reads the raw CSV, explores and cleans records, validates and transforms the data, writes the results to CSV, and can load valid records into MySQL.

## Project structure

- `main.py` — runs the ETL pipeline.
- `services/` — extraction, cleaning, validation, transformation, CSV output, and database loading.
- `config/database.py` — MySQL connection configuration loaded from environment variables.
- `data/housing_maintenance_raw.csv` — sample input dataset.
- `data/cleaned_maintenance.csv` and `data/rejected_records.csv` — sample pipeline outputs.

## Setup

From this directory, create and activate a virtual environment, then install the dependencies:

```shell
python -m venv .venv
```

On Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```shell
source .venv/bin/activate
```

Install the requirements and prepare the environment file:

```shell
python -m pip install -r requirements.txt
Copy-Item env.example .env
```

On macOS or Linux, use `cp env.example .env` instead of `Copy-Item`.

Edit `.env` with your MySQL connection details and make sure the database exists. Then run:

```shell
python main.py
```

The pipeline writes cleaned and rejected records under `data/` and attempts to load validated data into the `maintenance_requests` MySQL table.

## Configuration

Set `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` in `.env`. Never commit `.env` or real database credentials.
