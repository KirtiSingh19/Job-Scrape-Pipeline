from __future__ import annotations

import json
from pathlib import Path

from analysis.analyzer import JobAnalyzer
from scraper.scraper import scrape_all_pages
from utils.helpers import get_timestamp
from utils.logger import get_logger

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config" / "config.json"


def load_config() -> dict:
    with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
        return json.load(config_file)


def main() -> None:
    logger = get_logger()
    config = load_config()

    logger.info("🚀 Starting Job Scraper")
    all_jobs = scrape_all_pages(total_pages=config.get("total_pages", 5))
    logger.info("")
    logger.info(f"📊 TOTAL jobs scraped from all pages: {len(all_jobs)}")

    analyzer = JobAnalyzer(BASE_DIR / config.get("output_directory", "data"))
    cleaned_df = analyzer.clean_data(all_jobs)
    filtered_df = analyzer.filter_by_role(
        cleaned_df, config.get("role_filter", "python")
    )

    logger.info("")
    logger.info("💾 Saving results...")
    timestamp = get_timestamp()
    csv_path, excel_path = analyzer.save_outputs(filtered_df, timestamp)
    logger.info("🎉 Pipeline completed successfully!")
    logger.info("")
    logger.info(f"CSV saved to: {csv_path}")
    logger.info(f"Excel saved to: {excel_path}")


if __name__ == "__main__":
    main()
