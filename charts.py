import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Set visual style
sns.set_theme(style="whitegrid")

# 1. Database Connection
engine = create_engine("sqlite:///nasa_exoplanets.db")

# -------------------------------------------------------------
# CHART 1: Top Discovery Methods (Bar Chart)
# -------------------------------------------------------------
q1_sql = """
SELECT discoverymethod, COUNT(*) AS total_planets
FROM exoplanets
GROUP BY discoverymethod
ORDER BY total_planets DESC;
"""
df_methods = pd.read_sql_query(q1_sql, engine)

plt.figure(figsize=(10, 5))
sns.barplot(
    data=df_methods, 
    x="total_planets", 
    y="discoverymethod", 
    palette="viridis"
)
plt.title("Exoplanet Discoveries by Detection Method", fontsize=14, fontweight="bold")
plt.xlabel("Number of Planets Found")
plt.ylabel("Discovery Method")
plt.tight_layout()
plt.savefig("discoveries_by_method.png", dpi=300)
plt.show()

# -------------------------------------------------------------
# CHART 2: Discovery Trend Over Time (Line Chart)
# -------------------------------------------------------------
q4_sql = """
SELECT disc_year, COUNT(*) AS planets_found
FROM exoplanets
WHERE disc_year >= 2000
GROUP BY disc_year
ORDER BY disc_year ASC;
"""
df_timeline = pd.read_sql_query(q4_sql, engine)

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=df_timeline, 
    x="disc_year", 
    y="planets_found", 
    marker="o", 
    color="crimson", 
    linewidth=2.5
)
plt.title("Exoplanet Discovery Trends (2000 - Present)", fontsize=14, fontweight="bold")
plt.xlabel("Discovery Year")
plt.ylabel("Planets Found")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("discovery_trend_timeline.png", dpi=300)
plt.show()

# -------------------------------------------------------------
# EXPORT FOR EXCEL & POWER BI REPORTING
# -------------------------------------------------------------
df_methods.to_csv("summary_discovery_methods.csv", index=False)
df_timeline.to_csv("summary_yearly_trends.csv", index=False)

print("Visualizations generated and exported successfully!")