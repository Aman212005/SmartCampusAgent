# Smart Campus Attendance & Grade Warning Agent

A working Streamlit application that tracks attendance and quiz scores, flags subjects against configurable rules, estimates attendance recovery, calculates the minimum score needed in one pending assessment, and plots trends.

## Requirements
- Python 3.9+
- Internet connection for the first dependency installation

## Run on Windows

```bash
# 1. Open this folder in VS Code / terminal
# 2. Create a virtual environment
python -m venv .venv

# 3. Activate it
.venv\Scripts\activate

# 4. Install libraries
pip install -r requirements.txt

# 5. Start the app
streamlit run main.py
```

The browser should open automatically. If not, visit the local URL printed in the terminal (usually http://localhost:8501).

## Run on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

## CSV format

The CSV must contain these columns:

- `Date`: date such as `2026-08-01`
- `Subject`: subject name
- `Attendance`: `1` for present, `0` for absent
- `Quiz Score`: optional score from 0 to 100; leave blank if no quiz score was recorded

A sample dataset is included in `data/student_records.csv`. You can edit the table in the app, save it, import another CSV, or download the current records.

## Important calculation notes

- Attendance is calculated as attended sessions / recorded sessions.
- Attendance recovery estimates the minimum number of consecutive future classes that must be attended to reach the configured threshold.
- Risk is CRITICAL if attendance is below the configured minimum OR the quiz average is below the academic warning threshold. Missing quiz scores are shown as an information gap in the subject warning.
- The final assessment calculator assumes weighted assessments whose weights total 100%. Exactly one assessment score must be pending. Enter `-1` for a pending score.
- Configure thresholds in the sidebar to match your institution. This project uses example defaults (75% attendance and 40% pass / warning mark), not universal rules.

## Project structure

```text
SmartCampusAgent/
├── main.py
├── requirements.txt
├── README.md
└── data/
    └── student_records.csv
```
