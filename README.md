# Job listing aggregator for naval architects

Open jobs in India for naval architecture graduates across the whole marine field: ship design, survey and classification, shipyards, offshore and subsea, ship operations, government and defence, and teaching.

## 👉 [Open the job board](https://bububua-eng.github.io/job-listing-aggregator-for-naval-architects/)

**https://bububua-eng.github.io/job-listing-aggregator-for-naval-architects/**

Works on a phone. In the browser menu, tap **Add to Home screen** to open it like an app.

A phone-friendly job board that lists open naval architecture, ship design, hull structure and stability jobs in India. Jobs come from LinkedIn, Naukri, government and PSU shipyard notices, company career sites and other job boards.

The board runs as a Claude artifact. Its link opens on a phone or a computer.

## What's here

| Path | What it is |
|---|---|
| `site/index.html` | The page: filters (search, location, experience, source), job cards with an apply link, Save / Mark applied, a **Refresh list** button and a **Search the web for new jobs** button |
| `site/jobs.json` | The job list the page loads. This is the master list. |
| `scripts/merge_jobs.py` | Adds new jobs to `site/jobs.json`: skips duplicates, stamps the date added, removes expired listings |
| `job-hunt/daily-search.md` | Instructions the daily scheduled search follows |
| `scripts/new_jobs_message.py` | Writes the phone notification text for newly added jobs |
| `.github/workflows/notify.yml` | Sends a phone notification through ntfy when new jobs are pushed |
| `job-hunt/profile.md` | The search profile: target titles, skills, locations, experience band |
| `job-hunt/jobs-YYYY-MM-DD.md` | The job list from each search run |

## Daily new-job notifications

A scheduled Claude task runs every morning (about 7:45 AM India time). It:

1. Searches LinkedIn, Naukri, government and PSU notices, company career sites and other boards, following `job-hunt/daily-search.md`.
2. Adds new jobs with `scripts/merge_jobs.py` and pushes them, so GitHub Pages updates the site.
3. Opens a GitHub issue listing the new jobs.
4. Pushing new jobs runs `.github/workflows/notify.yml`, which sends a phone notification through the free ntfy app. Setup: install ntfy, subscribe to a private topic name, and save that name as the repository secret `NTFY_TOPIC`.

On the site, newly found jobs show a **New** badge for three days, and the **New** filter lists only them.

## How refresh works

- **Refresh list** reloads `jobs.json` and any jobs stored in the artifact's database.
- **Search the web for new jobs** asks Claude to run a web search and saves new finds to the artifact's database. These appear under "Live search". Only claude.ai can run this, so it doesn't work in a plain browser.

## GitHub Pages

`.github/workflows/pages.yml` publishes `site/` to GitHub Pages on every push to `main` that changes `site/`. You can also start it by hand from the Actions tab.

One-time setup in GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**. On a free GitHub account, Pages only works for public repositories.

Once it's set up, the site is at `https://bububua-eng.github.io/job-listing-aggregator-for-naval-architects/`.

On GitHub Pages, **Refresh list** reloads `jobs.json` as of the latest push. The **Search the web for new jobs** button is hidden there, because it needs claude.ai.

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
