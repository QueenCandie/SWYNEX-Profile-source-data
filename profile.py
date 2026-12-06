import json
import re
import pandas as pd

# Put practice-data.csv in the same folder as this script,
# or replace the name below with the full path.
INPUT_FILE = "/storage/emulated/0/Download/SWYNEX-Profile-source-data/input/practice-data.csv"

EXPECTED = ["event_id", "order_id", "updated_at", "region", "amount", "status"]
TS = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")


def profile(path):
    d = pd.read_csv(path, dtype=str, keep_default_na=False)
    r = {"file": path, "rows": len(d), "columns": list(d.columns)}

    if list(d.columns) != EXPECTED:
        r["error"] = "unexpected columns"
        return r
    if len(d) == 0:
        r["warning"] = "input has headers but zero rows; nothing to profile"
        return r

    for k in ("event_id", "order_id"):
        v = d[k]
        r[k] = {
            "blank": int((v.str.strip() == "").sum()),
            "distinct": int(v.nunique()),
            "duplicate_rows": int(v.duplicated(keep=False).sum()),
            "duplicate_values": sorted(v[v.duplicated()].unique().tolist()),
        }

    t = pd.to_datetime(d.updated_at, errors="coerce", utc=True,
                       format="%Y-%m-%dT%H:%M:%SZ")
    now = pd.Timestamp.now(tz="UTC")
    r["updated_at"] = {
        "blank": int((d.updated_at.str.strip() == "").sum()),
        "bad_format": int((~d.updated_at.str.match(TS)).sum()),
        "unparseable": int(t.isna().sum()),
        "future": int((t > now).sum()),
        "min": str(t.min()),
        "max": str(t.max()),
        "duplicate_timestamps": int(t.duplicated().sum()),
        "sorted_ascending": bool(t.dropna().is_monotonic_increasing),
    }

    dup = d[d.event_id.duplicated(keep=False)]
    if len(dup) > 0:
        r["conflicting_versions"] = int(
            (dup.groupby("event_id").updated_at.nunique() > 1).sum())
    else:
        r["conflicting_versions"] = 0
    return r


print(json.dumps(profile(INPUT_FILE), indent=2))
