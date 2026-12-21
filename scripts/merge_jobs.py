"""Merge newly found jobs into site/jobs.json.

Usage:
    python3 scripts/merge_jobs.py NEW_JOBS.json [--summary new-jobs.md]

NEW_JOBS.json is a JSON array of job objects. Required keys: role, company, url (https).
Optional keys: company_type, category ("govt" or "private"), source, location, exp_asked,
qualification, salary, posted, posted_date (YYYY-MM-DD), last_date (YYYY-MM-DD), verified,
jd_text, notes, alternates (list of https URLs).

The script:
- skips jobs whose URL, or company + role, is already listed
- stamps each new job with an id and today's date in "added" (India time)
- removes listings whose last_date has passed
- writes site/jobs.json and, with --summary, a Markdown list of the new jobs
- prints how many jobs it added and removed
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
JOBS = os.path.join(ROOT, "site", "jobs.json")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SOURCES = {"Govt / PSU", "LinkedIn", "Naukri", "Company site", "Other boards"}


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def make_id(job):
    base = re.sub(r"[^a-z0-9]+", "-", f"{job['company']} {job['role']}".lower())[:60].strip("-")
    digest = hashlib.md5((job["url"] + job["role"]).encode()).hexdigest()[:5]
    return f"{base}-{digest}"


def clean(job, today):
    out = {k: job[k] for k in job if job[k] not in (None, "")}
    for key in ("role", "company", "url"):
        if not str(out.get(key, "")).strip():
            raise ValueError(f"missing {key}")
    if not str(out["url"]).startswith("https://"):
        raise ValueError("url must start with https://")
    out["category"] = "govt" if out.get("category") == "govt" else "private"
    if out["category"] == "govt":
        out["source"] = "Govt / PSU"
    elif out.get("source") not in SOURCES:
        out["source"] = "Other boards"
    for key in ("posted_date", "last_date"):
        if key in out and not DATE.match(str(out[key])):
            del out[key]
    out["alternates"] = [u for u in out.get("alternates", []) if str(u).startswith("https://")]
    if not out["alternates"]:
        del out["alternates"]
    out["verified"] = bool(out.get("verified", False))
    out["added"] = today
    out["id"] = make_id(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("new_jobs")
    ap.add_argument("--summary")
    args = ap.parse_args()

    today = dt.datetime.now(IST).date().isoformat()
    data = json.load(open(JOBS, encoding="utf-8"))
    jobs = data["jobs"]
    incoming = json.load(open(args.new_jobs, encoding="utf-8"))
    if isinstance(incoming, dict):
        incoming = incoming.get("jobs", [])

    before = len(jobs)
    jobs = [j for j in jobs if not (j.get("last_date") and j["last_date"] < today)]
    removed = before - len(jobs)

    urls = {j["url"] for j in jobs}
    pairs = {(norm(j["company"]), norm(j["role"])) for j in jobs}
    added = []
    for raw in incoming:
        try:
            job = clean(raw, today)
        except ValueError as err:
            print(f"skipped ({err}): {raw.get('role')} / {raw.get('company')}", file=sys.stderr)
            continue
        pair = (norm(job["company"]), norm(job["role"]))
        if job["url"] in urls or pair in pairs:
            continue
        if job.get("last_date") and job["last_date"] < today:
            continue
        urls.add(job["url"])
        pairs.add(pair)
        added.append(job)

    data["jobs"] = added + jobs
    data["updated"] = dt.datetime.now(IST).strftime("%-d %b %Y")
    with open(JOBS, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=0)

    if args.summary:
        lines = [f"{len(added)} new naval architect job(s) found on {today}.", ""]
        for j in added:
            bits = [j.get("location"), j.get("exp_asked"), f"last date {j['last_date']}" if j.get("last_date") else ""]
            lines.append(f"- **{j['role']}** at {j['company']} ({', '.join(b for b in bits if b)}) — [open]({j['url']})")
        lines += ["", "Job board: https://bububua-eng.github.io/job-listing-aggregator-for-naval-architects/"]
        open(args.summary, "w", encoding="utf-8").write("\n".join(lines) + "\n")

    print(f"added {len(added)}, removed {removed} expired, total {len(data['jobs'])}")


if __name__ == "__main__":
    main()
