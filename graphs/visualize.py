import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# Connect to MySQL
engine = create_engine("mysql+pymysql://root:Root%40123@localhost/imdb")

# -------------------------
# Graph 1: Top 10 Rated Movies
# -------------------------
query1 = """
SELECT Series_Title, IMDB_Rating
FROM movies
ORDER BY IMDB_Rating DESC
LIMIT 10;
"""

df1 = pd.read_sql(query1, engine)

plt.figure(figsize=(12,6))
plt.bar(df1["Series_Title"], df1["IMDB_Rating"])
plt.title("Top 10 Highest Rated Movies")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("graphs/top10_movies.png")
plt.show()

# -------------------------
# Graph 2: Top 10 Directors
# -------------------------
query2 = """
SELECT Director, COUNT(*) AS Movies
FROM movies
GROUP BY Director
ORDER BY Movies DESC
LIMIT 10;
"""

df2 = pd.read_sql(query2, engine)

plt.figure(figsize=(10,6))
plt.bar(df2["Director"], df2["Movies"])
plt.title("Top Directors")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("graphs/top_directors.png")
plt.show()

# -------------------------
# Graph 3: Movies by Certificate
# -------------------------
query3 = """
SELECT Certificate, COUNT(*) AS Total
FROM movies
GROUP BY Certificate;
"""

df3 = pd.read_sql(query3, engine)

plt.figure(figsize=(8,8))
plt.pie(df3["Total"], labels=df3["Certificate"], autopct="%1.1f%%")
plt.title("Movies by Certificate")
plt.savefig("graphs/certificate_pie.png")
plt.show()

# -------------------------
# Graph 4: Movies Released Per Year
# -------------------------
query4 = """
SELECT Released_Year, COUNT(*) AS Total
FROM movies
GROUP BY Released_Year
ORDER BY Released_Year;
"""

df4 = pd.read_sql(query4, engine)

plt.figure(figsize=(12,6))
plt.plot(df4["Released_Year"], df4["Total"])
plt.xticks(rotation=90)
plt.title("Movies Released Per Year")
plt.tight_layout()
plt.savefig("graphs/movies_per_year.png")
plt.show()

print("All graphs created successfully!")