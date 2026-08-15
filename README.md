# 🌌 NASA Exoplanet Analytics & ETL Pipeline

An end-to-end data analytics project processing over 5,000 exoplanet discovery records from NASA's Exoplanet Archive using Python (Pandas, Seaborn, SQLAlchemy), SQLite, and automated Excel reporting.
---
## 📌 Project Overview

This project demonstrates a complete data analytics pipeline:
1. **Data Ingestion & Cleaning:** Processing raw astronomical data, handling missing values, and standardizing data types using Pandas.
2. **Database & ETL Pipeline:** Structuring and loading clean data into a relational SQLite database using SQLAlchemy.
3. **SQL Analytics:** Writing optimized SQL queries to extract key trends across planetary mass, radii, orbital periods, and discovery methods.
4. **Data Visualizations:** Generating publication-quality charts using Matplotlib and Seaborn.
5. **Excel Reporting:** Exporting structured multi-tab summaries to formatted Excel workbooks (`.xlsx`).

---

## 🛠 Tech Stack & Tools

* **Language:** Python 3.x
* **Data Processing:** Pandas, NumPy
* **Database & SQL:** SQLite, SQLAlchemy
* **Visualization:** Seaborn, Matplotlib
* **Reporting:** OpenPyXL / Excel

---

## 📊 Key Insights & Analytics

* **Dominant Discovery Method:** Over **81%** of exoplanets were discovered using the **Transit Method**, largely driven by NASA's Kepler and TESS missions.
* **Discovery Peaks:** Historical spikes occurred in **2014** and **2016** due to major Kepler target validation releases.
* **Methodology Differences:** The Transit method favors detecting smaller planets (average ~2.15 Earth radii), whereas Radial Velocity detects larger gas giants (average ~5.42 Earth radii).

---

## 📁 Repository Structure

```text
├── nasa_exoplanets_cleaned.csv         # Cleaned exoplanet dataset
├── nasa_exoplanets.db                  # SQLite database (ETL output)
├── day3_sql.py                         # SQL queries script
├── charts.py                           # Data visualization script
├── excel_report.py                     # Excel report generator script
├── NASA_Exoplanets_Excel_Report.xlsx   # Final formatted Excel report
├── discoveries_by_method.png           # Bar chart (Detection methods)
└── discovery_trend_timeline.png        # Line chart (Yearly trends)
