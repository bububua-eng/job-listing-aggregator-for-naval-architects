"""Print a phone-notification message for jobs added between two versions of site/jobs.json.

Usage: python3 scripts/new_jobs_message.py OLD.json NEW.json
Prints nothing when no job was added.
"""
import json
import sys


def load(path):
    try:
        return json.load(open(path, encoding="utf-8")).get("jobs", [])
    except (OSError, ValueError):
        return []


old_ids = {j.get("id") for j in load(sys.argv[1])}
new = [j for j in load(sys.argv[2]) if j.get("id") not in old_ids]
if new:
    lines = [f"{j.get('role')} – {j.get('company')}" + (f" ({j['location']})" if j.get("location") else "") for j in new[:8]]
    if len(new) > 8:
        lines.append(f"…and {len(new) - 8} more")
    print(f"{len(new)} new marine job{'s' if len(new) > 1 else ''}")
    print("\n".join(lines))
