# 🚀 Job-Scrape-Pipeline

A production-style Python data pipeline that scrapes job listings from local HTML pages, cleans and filters the data, and exports structured datasets to CSV and Excel.

This project demonstrates real-world **web scraping + data processing + automation workflow** practices.

---

## 📌 Project Overview

**Job-Scrape-Pipeline** simulates a real job scraping workflow using locally stored HTML pages.  
Instead of scraping live websites, this project focuses on building a **clean, modular, and production-ready data pipeline**.

The pipeline automatically:

- Crawls multiple pages
- Extracts job listings
- Cleans and normalizes data
- Removes duplicates
- Filters by role keywords
- Exports results to CSV and Excel

---

## ✨ Features

- Multi-page scraping from local HTML files  
- BeautifulSoup HTML parsing  
- Data cleaning and normalization  
- Duplicate removal  
- Role-based job filtering  
- Timestamped output files  
- CSV + Excel export  
- Clear pipeline progress logs  
- Modular project architecture  

---

## 🗂 Project Structure

job_scrape_pipeline/
│
├── scraper/        # Scraping logic
├── analysis/       # Cleaning & filtering modules
├── utils/          # Helper utilities & logging
├── config/         # Project configuration
├── data/           # Generated output files
├── sample_site/    # Local HTML pages to scrape
│
├── main.py         # Pipeline entry point
├── requirements.txt
└── README.md

---

## ⚙️ Installation

Clone the repository and install dependencies.

```bash
git clone https://github.com/your-username/job-scrape-pipeline.git
cd job-scrape-pipeline
pip install -r requirements.txt