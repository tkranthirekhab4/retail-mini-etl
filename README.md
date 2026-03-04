# Retail Mini ETL Project

A beginner-friendly Python project for data extraction, transformation, and loading.

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv .venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
.venv\Scripts\activate
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the ETL Script
```bash
python src/etl.py
```

### 5. Run Tests
```bash
pytest tests/
```

## Project Structure

- `src/` - Source code files
- `tests/` - Test files
- `data/raw/` - Raw data files (gitignored)
- `data/processed/` - Processed data files (gitignored)
- `db/` - Database files (gitignored)
- `docs/` - Documentation files

## Dependencies

- `pandas` - Data manipulation and analysis
- `pytest` - Testing framework
