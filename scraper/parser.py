from __future__ import annotations

from bs4 import BeautifulSoup


def parse_job_cards(html_content: str) -> list[dict]:
    """Parse job cards from an HTML page."""
    soup = BeautifulSoup(html_content, "html.parser")
    jobs: list[dict] = []

    for card in soup.select(".job-card"):
        title_node = card.select_one(".job-title")
        company_node = card.select_one(".company-name")
        location_node = card.select_one(".location")
        salary_node = card.select_one(".salary")
        description_node = card.select_one(".job-description")
        date_node = card.select_one(".posting-date")
        link_node = card.select_one(".job-link")

        jobs.append(
            {
                "job_title": title_node.get_text(strip=True) if title_node else "",
                "company_name": company_node.get_text(strip=True) if company_node else "",
                "location": location_node.get_text(strip=True) if location_node else "",
                "salary": salary_node.get_text(strip=True) if salary_node else "",
                "job_description": description_node.get_text(strip=True) if description_node else "",
                "posting_date": date_node.get_text(strip=True) if date_node else "",
                "job_link": link_node.get("href", "").strip() if link_node else "",
            }
        )

    return jobs
