import csv
import io
import json


def export_events(events: list[dict], fmt: str = "csv") -> str:
    if fmt == "json":
        return json.dumps(events)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["id", "type", "amount"])
    writer.writeheader()
    for ev in events:
        writer.writerow({k: ev.get(k, "") for k in ("id", "type", "amount")})
    return buf.getvalue()
