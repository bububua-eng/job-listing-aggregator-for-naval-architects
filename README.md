# Job listing aggregator for naval architects

A phone-friendly job board that lists open naval architecture, ship design, hull structure and stability jobs in India. Jobs come from LinkedIn, Naukri, government and PSU shipyard notices, company career sites and other job boards.

The board runs as a Claude artifact. Its link opens on a phone or a computer.

## What's here

| Path | What it is |
|---|---|
| `site/index.html` | The page: filters (search, location, experience, source), job cards with an apply link, Save / Mark applied, a **Refresh list** button and a **Search the web for new jobs** button |
| `site/jobs.json` | The job list the page loads |
| `scripts/build_jobs.py` | Builds `site/jobs.json`. Edit the entries in it, then run `python3 scripts/build_jobs.py` |
| `job-hunt/profile.md` | The search profile: target titles, skills, locations, experience band |
| `job-hunt/jobs-YYYY-MM-DD.md` | The job list from each search run |

## How refresh works

- **Refresh list** reloads `jobs.json` and any jobs stored in the artifact's database.
- **Search the web for new jobs** asks Claude to run a web search and saves new finds to the artifact's database. These appear under "Live search". Only claude.ai can run this, so it doesn't work in a plain browser.

## Run locally

```bash
cd site && python3 -m http.server 8000
```

Then open http://localhost:8000. Live search and the database only work when the page runs as a claude.ai artifact.

## Caveats

Listings come from web search results. Most posting dates could not be checked on the job pages, so each card says either "Date confirmed" or "Check date". Open the link and check the date before you apply.

## Planned

- Emailing recruiters (drafts that you review and send yourself)
- Tailoring the resume to each job
