from __future__ import annotations

from pathlib import Path

from scraper.parser import parse_job_cards


BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_SITE_DIR = BASE_DIR / "sample_site"


def scrape_page(page_number: int) -> list[dict]:
    """Scrape a single local HTML page."""
    page_path = SAMPLE_SITE_DIR / f"page_{page_number}.html"
    if not page_path.exists():
        print(f"⚠️ Page {page_number} not found: {page_path.name}")
        return []

    print(f"📄 Scraping Page {page_number}...")
    html_content = page_path.read_text(encoding="utf-8")
    jobs = parse_job_cards(html_content)
    print(f"✅ {len(jobs)} jobs found on page {page_number}")
    return jobs


def scrape_all_pages(total_pages: int = 5) -> list[dict]:
    """Scrape every configured page and return all jobs."""
    print("📄 Scraping ALL pages")
    print()

    all_jobs: list[dict] = []
    for page_number in range(1, total_pages + 1):
        jobs = scrape_page(page_number)
        all_jobs.extend(jobs)

    return all_jobs
