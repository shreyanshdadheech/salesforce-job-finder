# salesforce-job-finder

**Turn "who is hiring for X" into a clean lead list.** Find fresh job posts for any role across the major job boards and export them as CSV, ready for buyer-intent research or recruiting outreach.

A company hiring for a skill is a company that uses, or is actively adopting, that skill. Point this at **Salesforce Marketing Cloud**, **Agentforce**, **Pardot**, or literally any role, and it returns recent openings with company, title, location, date posted, salary (when listed), and a direct link.

## How it works

Wraps [python-jobspy](https://github.com/speedyapply/JobSpy) to pull recent postings from **LinkedIn, Indeed, Glassdoor, Google Jobs and ZipRecruiter** in one pass, deduped into a single CSV. No login and no API keys.

## Quick start

```bash
pip install -r requirements.txt

python3 find_jobs.py "Salesforce Marketing Cloud" --location "United States" --days 7 > jobs.csv
python3 find_jobs.py "Agentforce" --location "India" --days 14 --sites linkedin,indeed
```

Options: `--location`, `--days` (freshness window), `--results` (per board), `--sites` (comma list).

## From list to outreach

The CSV drops straight into any cold-email or CRM workflow. Pair it with [email-pattern-finder](https://github.com/shreyanshdadheech/email-pattern-finder) to turn the hiring companies into verifiable contacts.

## Notes

- Scraping job boards may be subject to each site's terms; use reasonable volumes and your own judgment.
- No data or keys ship with this repo.

## License

MIT
