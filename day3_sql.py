import pandas as pd
from sqlalchemy import create_engine

#loading the data 
df_cleaned = pd.read_csv("nasa_exoplanets_cleaned.csv")

#making sql connection -> where we "load" the data in csv(temp-form) into relational db(permanent)
engine = create_engine("sqlite:///nasa_exoplanets.db")

#he after connection, we are converting the flat-data(csv-form) to relational db using -> to_sql()
df_cleaned.to_sql("exoplanets", con=engine, if_exists="replace", index=False)

#here, we are reading the data using .read_sql_query() from engine, engine has the connection + and we also connected in previous step
query_result = pd.read_sql_query("SELECT * FROM exoplanets LIMIT 5", engine)

#printing
print("--- SQL INGESTION SUCCESSFUL ---")
print(query_result)

print("Database connected! Lets pull some information.\n")

#Query-1
#Which discovery methods (e.g., Transit, Radial Velocity) have discovered the most planets?
query1 = """
SELECT 
    discoverymethod, 
    COUNT(*) AS total_planets
FROM exoplanets
GROUP BY discoverymethod
ORDER BY total_planets DESC;
"""

df_q1 = pd.read_sql_query(query1, engine)
print("--- Query 1: Planets Discovered per Method ---")
print(df_q1)
print("\n")


#checking the column names
print(pd.read_sql_query("SELECT * FROM exoplanets LIMIT 1", engine).columns)


#Query-2
#Filtering for planets with a radius between $0.8$ and $1.5$ Earth radii (pl_rade).
query2 = """
SELECT 
    pl_name, 
    disc_year, 
    discoverymethod,
    pl_rade AS radius_earth_units
FROM exoplanets
WHERE pl_rade BETWEEN 0.8 AND 1.5
ORDER BY pl_rade ASC;
"""

df_q2 = pd.read_sql_query(query2, engine)
print("--- Query 2: Earth-Sized Planets ---")
print(df_q2.head(10))
print("\n")

#Query-3
#Calculating average radius (pl_rade) and -
# - average orbital period (pl_orbper) for each discovery method.
query3 = """
SELECT 
    discoverymethod,
    COUNT(*) AS planet_count,
    ROUND(AVG(pl_rade), 2) AS avg_radius_earth,
    ROUND(AVG(pl_orbper), 2) AS avg_orbital_period_days
FROM exoplanets
GROUP BY discoverymethod
HAVING COUNT(*) > 10
ORDER BY avg_radius_earth DESC;
"""

df_q3 = pd.read_sql_query(query3, engine)
print("--- Query 3: Average Radius and Orbital Period ---")
print(df_q3)
print("\n")

#Query-4
#Tracking discovery count per year.
query4 = """
SELECT 
    disc_year, 
    COUNT(*) AS planets_found
FROM exoplanets
WHERE disc_year >= 2000
GROUP BY disc_year
ORDER BY disc_year ASC;
"""

df_q4 = pd.read_sql_query(query4, engine)
print("--- Query 4: Discoveries by Year ---")
print(df_q4)
print("\n")

#Query-5
#Analyzing the average temperature of host stars (st_teff) grouped by discovery method
query5 = """
SELECT 
    discoverymethod,
    COUNT(*) AS total_planets,
    ROUND(AVG(st_teff), 2) AS avg_star_temp_kelvin
FROM exoplanets
WHERE st_teff IS NOT NULL
GROUP BY discoverymethod
ORDER BY avg_star_temp_kelvin DESC;
"""

df_q5 = pd.read_sql_query(query5, engine)
print("--- Query 5: Host Star Temperatures ---")
print(df_q5)