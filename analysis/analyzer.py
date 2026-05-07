from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils.helpers import extract_salary_number


class JobAnalyzer:
    REQUIRED_COLUMNS = [
        "job_title",
        "company_name",
        "location",
        "salary",
        "job_description",
        "posting_date",
        "job_link",
    ]

    DUPLICATE_COLUMNS = ["job_title", "company_name", "location", "job_link"]

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def clean_data(self, jobs: list[dict]) -> pd.DataFrame:
        """Clean raw scraped jobs and return a safe DataFrame."""
        if not jobs:
            df = pd.DataFrame(columns=self.REQUIRED_COLUMNS + ["salary_numeric"])
            print("🧹 Total cleaned jobs: 0")
            return df

        df = pd.DataFrame(jobs)

        for column in self.REQUIRED_COLUMNS:
            if column not in df.columns:
                df[column] = ""

        df = df[self.REQUIRED_COLUMNS].copy()

        for column in self.REQUIRED_COLUMNS:
            df[column] = df[column].fillna("").astype(str).str.strip()

        df = df.drop_duplicates(subset=self.DUPLICATE_COLUMNS).reset_index(drop=True)
        df["salary_numeric"] = df["salary"].apply(extract_salary_number)

        print(f"🧹 Total cleaned jobs: {len(df)}")
        return df

    def filter_by_role(self, df: pd.DataFrame, role: str) -> pd.DataFrame:
        """Filter jobs by role using case-insensitive title matching."""
        print()
        print("🎯 Applying Role Filter...")
        print("🔍 Filtering jobs...")

        if df.empty:
            print("✅ 0 matching jobs found")
            print("📊 Final jobs going to Excel: 0")
            return df.copy()

        filtered_df = df[df["job_title"].str.contains(role, case=False, na=False)].copy()
        print(f"✅ {len(filtered_df)} matching jobs found")
        print(f"📊 Final jobs going to Excel: {len(filtered_df)}")
        return filtered_df

    def save_outputs(self, df: pd.DataFrame, timestamp: str) -> tuple[Path, Path]:
        """Save filtered jobs to CSV and Excel."""
        csv_path = self.output_dir / f"jobs_{timestamp}.csv"
        excel_path = self.output_dir / f"jobs_{timestamp}.xlsx"

        df.to_csv(csv_path, index=False)
        df.to_excel(excel_path, index=False)

        return csv_path, excel_path
