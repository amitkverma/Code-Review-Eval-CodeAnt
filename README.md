# FastAPI Code

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Test

```bash
pytest -q
```

## Run The Demo API

Initialize the local SQLite database with deterministic demo data:

```bash
python scripts/init_demo_db.py
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Demo requests use the `X-User-Id` header. For example:

```bash
curl -H "X-User-Id: 2" http://127.0.0.1:8000/me
curl -H "X-User-Id: 2" http://127.0.0.1:8000/reports/team
```
