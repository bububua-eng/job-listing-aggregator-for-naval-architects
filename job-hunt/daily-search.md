# Daily job search (run by the scheduled Claude task)

Goal: find marine-field jobs that a naval architecture graduate qualifies for (see the fields in `job-hunt/profile.md`), opened since the last run, add them to the job board, and report them so the owner gets a phone notification.

## Steps

1. Read `job-hunt/profile.md` (target titles, skills, locations, experience) and `site/jobs.json` (jobs already listed).
2. Search the web for open jobs that are not listed yet. Run these searches, adapting the title and place:
   - LinkedIn: `site:linkedin.com/jobs "naval architect" India`, `"junior naval architect" Kochi OR Mumbai OR Goa`
   - Naukri: `site:naukri.com "naval architect"` (search snippets only, never fetch naukri.com pages)
   - Government / PSU: `Cochin Shipyard recruitment naval architecture`, `Mazagon Dock recruitment`, `GRSE recruitment`, `Hindustan Shipyard recruitment`, `Goa Shipyard recruitment`, `Indian Navy naval architecture entry`, `IRClass careers`, `DRDO NSTL NPOL naval architecture`, `mysarkarinaukri naval architect`, `freejobalert shipyard recruitment`
   - Company sites: `"naval architect" careers India`, `"hull structural engineer" India job`, `"ship design engineer" job India`
   - Other boards: `"naval architect" job Kochi`, `"naval architect" fresher India`
   - Survey & class: `"marine surveyor" job India`, `"plan approval engineer" hull India`, `IRClass OR DNV OR ABS OR "Lloyd's Register" OR "Bureau Veritas" careers India surveyor`, `"marine warranty surveyor" India`
   - Shipyard & production: `shipyard "graduate engineer trainee" naval architecture`, `shipyard production engineer hull India`, `ship repair engineer job Kochi OR Mumbai OR Goa`, `L&T shipbuilding Kattupalli careers`
   - Offshore & subsea: `"offshore structural engineer" India`, `"mooring engineer" OR "floating systems" India job`, `"marine operations engineer" India`, `subsea engineer India fresher`
   - Ship operations: `"technical superintendent" naval architect`, `"fleet technical" engineer ship management Mumbai`
   - Government & teaching: `DG Shipping "engineer and ship surveyor" recruitment`, `port trust naval architect recruitment`, `IWAI recruitment naval architect`, `"ocean engineering" OR "naval architecture" project associate OR assistant professor`
3. Keep a job only if all of these hold:
   - It is a marine-field role that a naval architecture degree qualifies for: design and analysis, survey and classification, shipyard and production, offshore and subsea, ship operations, government/defence/PSU, or teaching and research (details in `job-hunt/profile.md`). Skip roles that need a seagoing certificate of competency unless naval architects are eligible.
   - It is in India, or in the Gulf or Singapore and open to Indian applicants.
   - It asks for at most 5 years of minimum experience.
   - Its application is still open: no passed last date, no "no longer accepting applications".
   - It names the employer. Drop agency posts for an unnamed client.
   - Its URL starts with https:// and came from a search result or page you actually saw. Never invent a job, company, link or date.
4. Write the kept jobs to `/tmp/new-jobs.json` as a JSON array. Keys: `role`, `company`, `url`, `company_type`, `category` (`govt` or `private`), `source` (`Govt / PSU`, `LinkedIn`, `Naukri`, `Company site` or `Other boards`), `field` (`Design & analysis`, `Survey & class`, `Shipyard & production`, `Offshore & subsea`, `Ship operations`, `Defence & services` or `Teaching & research`), `location`, `exp_asked`, `qualification`, `salary`, `posted` (as shown, e.g. "2 days ago"), `posted_date` and `last_date` (YYYY-MM-DD or leave out), `verified` (true only if you read the date on the job page itself), `jd_text` (2–3 sentence summary of duties and requirements), `notes`, `alternates` (other https links for the same job).
5. Run `python3 scripts/merge_jobs.py /tmp/new-jobs.json --summary /tmp/new-jobs.md`. It skips duplicates and removes expired listings.
6. If the script changed `site/jobs.json`, commit it with a message like `Add N new jobs (YYYY-MM-DD)` and push to `main`. GitHub Pages then updates the site within a few minutes.
7. If it added at least one job, open a GitHub issue with the REST API (the `gh issue` commands use GraphQL, which is blocked here):
   `gh api repos/bububua-eng/job-listing-aggregator-for-naval-architects/issues -f title="N new marine jobs – YYYY-MM-DD" -F body=@/tmp/new-jobs.md`
   Try once; if it is refused, carry on.
   Pushing `site/jobs.json` also triggers `.github/workflows/notify.yml`, which sends the phone notification.
8. Finish with a short message, which becomes the phone notification:
   - New jobs: `N new marine jobs` followed by one line per job (role, company, place) and the board link https://bububua-eng.github.io/job-listing-aggregator-for-naval-architects/
   - None: `No new marine jobs today.`

Do not apply to jobs, contact recruiters or log in to any job site.
