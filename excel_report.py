import pandas as pd
from sqlalchemy import create_engine

# 1. Connect to your SQLite database
engine = create_engine("sqlite:///nasa_exoplanets.db")

# 2. Query data for Discovery Methods Summary
query_methods = """
SELECT 
    discoverymethod AS "Discovery Method",
    COUNT(*) AS "Total Planets Found",
    ROUND(AVG(pl_rade), 2) AS "Avg Planet Radius (Earth R)",
    ROUND(AVG(pl_orbper), 2) AS "Avg Orbital Period (Days)"
FROM exoplanets
GROUP BY discoverymethod
ORDER BY "Total Planets Found" DESC;
"""
df_methods = pd.read_sql_query(query_methods, engine)

# 3. Query data for Yearly Trends Summary
query_trends = """
SELECT 
    disc_year AS "Discovery Year",
    COUNT(*) AS "Planets Discovered"
FROM exoplanets
WHERE disc_year >= 2000
GROUP BY disc_year
ORDER BY disc_year ASC;
"""
df_trends = pd.read_sql_query(query_trends, engine)

# 4. Save both summary tables into a formatted Excel workbook (.xlsx)
with pd.ExcelWriter("NASA_Exoplanets_Excel_Report.xlsx", engine="openpyxl") as writer:
    df_methods.to_excel(writer, sheet_name="Discovery Methods", index=False)
    df_trends.to_excel(writer, sheet_name="Yearly Trends", index=False)

print("Success! 'NASA_Exoplanets_Excel_Report.xlsx' has been created in your project folder.")
