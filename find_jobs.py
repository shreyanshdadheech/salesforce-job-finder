#!/usr/bin/env python3
"""Find fresh job posts for a role across job boards, as a clean CSV lead list.

Built for buyer-intent and talent outreach: a company hiring for a skill is a company
that uses (or is adopting) it. Point it at "Salesforce Marketing Cloud", "Agentforce",
or any role, and it returns recent openings with company, title, location, date and link.

Uses python-jobspy (LinkedIn, Indeed, Glassdoor, Google, ZipRecruiter). No login, no keys.

Usage:
    python3 find_jobs.py "Salesforce Marketing Cloud" --location "United States" --days 7 > jobs.csv
"""
import argparse
import sys

def main() -> None:
    ap = argparse.ArgumentParser(description="Find recent job posts for a role as a CSV lead list.")
    ap.add_argument("term", help='search term, e.g. "Salesforce Marketing Cloud"')
    ap.add_argument("--location", default="United States")
    ap.add_argument("--days", type=int, default=7, help="only posts from the last N days")
    ap.add_argument("--results", type=int, default=50, help="results per board")
    ap.add_argument("--sites", default="linkedin,indeed,google",
                    help="comma list: linkedin,indeed,glassdoor,google,zip_recruiter")
    args = ap.parse_args()

    try:
        from jobspy import scrape_jobs
    except ImportError:
        sys.exit("Install dependencies first:  pip install -r requirements.txt")

    df = scrape_jobs(
        site_name=[s.strip() for s in args.sites.split(",") if s.strip()],
        search_term=args.term,
        location=args.location,
        results_wanted=args.results,
        hours_old=args.days * 24,
        google_search_term=f"{args.term} jobs near {args.location} since yesterday",
    )
    if df is None or len(df) == 0:
        sys.stderr.write("No jobs found for that term and window.\n")
        return

    keep = [c for c in ("title", "company", "location", "date_posted",
                        "job_url", "site", "is_remote", "min_amount", "max_amount") if c in df.columns]
    df[keep].to_csv(sys.stdout, index=False)
    sys.stderr.write(f"{len(df)} jobs written.\n")


if __name__ == "__main__":
    main()
