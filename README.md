# SWYNEX-Profile-source-data

Task 1 (Data Engineering Internship): profile key uniqueness and timestamps.
All data is **synthetic** practice data.

## Workflow (original -> output)
`input/practice-data.csv` (original, unchanged) -> `profile.py` -> `output/*.log` -> summarised in `profile_report.md` -> tests recorded in `validation-template.csv`

## Files
- `input/`: original practice data and data dictionary (unchanged)
- `synthetic/empty.csv`: headers-only file (synthetic, for the empty-input test)
- `synthetic/violations.csv`: 10 rows with injected faults (synthetic, for the violation test)
- `profile.py`: the profiling script (read-only, never edits the input)
- `output/`: logs and screenshots of each run
- `profile_report.md`: the profile report (main deliverable)
- `validation-template.csv`: 3 validation cases with expected result, observed result and evidence

## Tools
Python 3 and pandas. Run on a computer and also on Android using Pydroid 3.

## How to reproduce
1. Install pandas: `pip install pandas`
2. Set `INPUT_FILE` near the top of `profile.py` to the file you want to profile
   (`input/practice-data.csv`, `synthetic/empty.csv` or `synthetic/violations.csv`).
3. Run: `python profile.py`

In Pydroid 3 the input path is set directly in the script (full path) instead of being passed as an argument.

## Assumptions
- `event_id` is the intended unique key; `order_id` is a reference.
- `updated_at` is UTC in ISO 8601 format (`YYYY-MM-DDTHH:MM:SSZ`).
- No values were changed, filled or removed.

## Limitations
- Small, unusually regular sample (160 rows, hourly timestamps), so it is generated rather than real data.
- Violation tests cover only the faults injected into `synthetic/violations.csv`.
- Currency of `amount` and allowed values of `region` and `status` are not documented, so they are not validated.
- "Future" depends on the date the script is run.
