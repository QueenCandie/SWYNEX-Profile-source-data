"""Profile key uniqueness and timestamps of an ETL source CSV (read-only; never modifies input).
Usage: python profile.py <input.csv> [output.json]"""
import sys, json, re
import pandas as pd

EXPECTED = ["event_id","order_id","updated_at","region","amount","status"]
TS = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")

def profile(path):
    d = pd.read_csv(path, dtype=str, keep_default_na=False)  # text only: no silent conversion
    r = {"file": path, "rows": len(d), "columns": list(d.columns)}
    if list(d.columns) != EXPECTED:
        r["error"] = f"unexpected columns, expected {EXPECTED}"
        return r
    if len(d) == 0:
        r["warning"] = "input has headers but zero rows; nothing to profile"
        return r
    for k in ("event_id", "order_id"):
        v = d[k]
        r[k] = {"blank": int((v.str.strip() == "").sum()),
                "distinct": int(v.nunique()),
                "duplicate_rows": int(v.duplicated(keep=False).sum()),
                "duplicate_values": sorted(v[v.duplicated()].unique().tolist())}
    t = pd.to_datetime(d.updated_at, errors="coerce", utc=True, format="%Y-%m-%dT%H:%M:%SZ")
    now = pd.Timestamp.now(tz="UTC")
    r["updated_at"] = {"blank": int((d.updated_at.str.strip() == "").sum()),
        "bad_format": int((~d.updated_at.str.match(TS)).sum()),
        "unparseable": int(t.isna().sum()),
        "future": int((t > now).sum()),
        "min": str(t.min()), "max": str(t.max()),
        "duplicate_timestamps": int(t.duplicated().sum()),
        "sorted_ascending": bool(t.dropna().is_monotonic_increasing)}
    dup = d[d.event_id.duplicated(keep=False)]
    r["conflicting_versions"] = int((dup.groupby("event_id").updated_at.nunique() > 1).sum()) if len(dup) else 0
    return r

if __name__ == "__main__":
    out = profile(sys.argv[1])
    s = json.dumps(out, indent=2)
    print(s)
    if len(sys.argv) > 2: open(sys.argv[2], "w").write(s)
