# Profile Report: Retail ETL source data (SYNTHETIC practice data)

**Input:** `input/practice-data.csv` (160 rows x 6 columns; identical to `practice-data.xlsx`, sheet `in`)
**Tool:** `profile.py` (Python 3 + pandas). All columns read as text so nothing is silently converted.

## 1. Key uniqueness
| Field | Rows | Distinct | Blank | Duplicates | Format |
|---|---|---|---|---|---|
| event_id | 160 | 160 | 0 | 0 | `EVENT-NNNN` (all match) |
| order_id | 160 | 160 | 0 | 0 | `ORDER-NNNN` (all match) |

**Finding:** `event_id` is a valid primary key. `order_id` is also unique here, so it is 1 event per order in this sample. That may not hold in real data, where an order could have several events.

## 2. Timestamps (`updated_at`)
| Check | Result |
|---|---|
| Blank | 0 |
| Not matching `YYYY-MM-DDTHH:MM:SSZ` | 0 |
| Unparseable | 0 |
| In the future (as of 2026-12-06) | 0 |
| Earliest | 2026-01-01 08:00:00Z |
| Latest | 2026-01-07 23:00:00Z |
| Duplicate timestamps | 0 |
| Sorted ascending | Yes |
| Spacing | Exactly 1 hour between every consecutive row (159 of 159 gaps) |
| Conflicting versions of a key | 0 (no duplicate keys, so no "latest wins" rule needed) |

**Finding:** timestamps are clean, UTC, in a single format.

## 3. Other fields (context only)
- region: South 47, East 41, North 40, West 32 (4 values, no blanks)
- status: pending 62, closed 51, open 47 (3 values, no blanks)
- amount: all numeric, 0 blanks, min 102, max 990, mean 518.81. Currency is not stated in the data dictionary.

## 4. Assumptions and decisions
1. `event_id` is the intended unique key; `order_id` is a reference.
2. `updated_at` is UTC (trailing `Z`) and strictly ISO 8601.
3. No values were changed, filled or removed. The original is untouched.
4. The data is entirely synthetic.

## 5. Validation
See `validation-template.csv` (3 cases, all PASS with logs in `output/`).

## 6. Limitations
- The sample is small (160 rows) and unusually clean; the perfectly regular hourly spacing shows it is generated, not real.
- Violation tests use a hand-made synthetic file and cover only the faults I injected (duplicate key, bad format, future date).
- `amount` currency, and the allowed lists for region and status, are not documented, so they are not validated.
- "Future" depends on the date the script is run.
