import csv, json, sys
from datetime import datetime, timedelta
from croniter import croniter
rows = list(csv.DictReader(sys.stdin))
results = []
for row in rows:
    expr = " ".join(row[k] for k in ("minute", "hour", "day", "month", "weekday"))
    base = datetime.fromisoformat(row["after"])
    results.append(croniter(expr, base).get_next(datetime).isoformat())
print(json.dumps(results, separators=(",", ":")))