# SWYNEX-Profile-source-data
Task 1 (Data Engineering Internship): profile key uniqueness and timestamps. All data is **synthetic**.

## Workflow (original -> output)
`input/practice-data.csv` (read-only original) -> `profile.py` -> `output/*.json` and `output/*.log` -> summarised in `profile_report.md` -> tests in `validation-template.csv`

## Files
- `input/` original practice data and data dictionary (unchanged)
- `synthetic/empty.csv` headers-only file; `synthetic/violations.csv` first 10 rows with injected faults (duplicate event_id, bad date, future date). Both labelled synthetic.
- `profile.py` the profiler; `output/` results and logs
- `profile_report.md` main deliverable; `validation-template.csv` test cases

## Reproduce
```
pip install pandas
python profile.py input/practice-data.csv output/practice-data.json
python profile.py synthetic/empty.csv output/empty.json
python profile.py synthetic/violations.csv output/violations.json
```

## Limitations
See section 6 of `profile_report.md`.
