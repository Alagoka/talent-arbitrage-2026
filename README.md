# 🌍 Global Talent Arbitrage & Macroeconomic Risk Analysis 2026

**Author:** Wilcox Davies Alagoka | Data Analyst | wilcox.alagoka@gmail.com
**Live Interactive Dashboard:** [View on Looker Studio](https://datastudio.google.com/reporting/81628690-b0fe-403e-a5cf-5305231cf433/page/Xt0xF)

---

## 📌 The Business Problem
As companies increasingly rely on distributed global workforces, talent acquisition teams face a complex challenge: **How do we identify emerging tech talent hubs that offer strong labor availability at affordable rate without exposing the business to geopolitical instability?**

Relying on static reports or singular metrics often leads to risky hiring strategies in regions prone to sudden economic downturns or massive brain drain.

## 💡 The Solution
I engineered an automated, cloud-based data pipeline that cross-references global unemployment rates against geopolitical stability indices and human capital flow (net migration). 

By extracting over a decade of macroeconomic data (2014–2025) for 235 countries, this project provides a dynamic Business Intelligence (BI) tool. The dashboard allows stakeholders to instantly visualize the intersection of labor availability and risk, enabling data-driven decisions for international recruitment and talent arbitrage.

---

## 🛠️ Technical Architecture & Skills Demonstrated

* **Data Extraction (Python/API):** Built a Python script (`fetch_data.py`) to programmatically query the World Bank REST API, navigating complex JSON/XML responses to extract specific macroeconomic indicators.
* **Cloud Data Warehousing (Google BigQuery):** Automated the loading of transformed data into a scalable cloud warehouse, managing a dataset of **4,700 unique records**.
* **Data Transformation (SQL/Pandas):** Cleaned raw datasets and applied aggregation logic to prevent data skewing (e.g., calculating the precise global baseline Average Stability Index of **0.63** and Average Unemployment Rate of **7.3%**).
* **Data Visualization (Looker Studio):** Designed an executive-facing interactive dashboard utilizing multidimensional bubble charts and choropleth maps to display complex talent flows.

---

## 📂 Repository Structure

```text
talent-arbitrage-2026/
├── .gitignore                      # Instructions for Git to ignore sensitive files
├── README.md                       # Main project documentation (this file)
└── global_talent_analysis_2026/    # Core project directory
    ├── fetch_data.py               # Python ETL script for API extraction
    └── service_account_template.json # Template for BigQuery authentication