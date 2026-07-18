import pandas as pd
from sqlalchemy import create_engine

# Read cleaned dataset
df = pd.read_csv("data/imdb_cleaned.csv")

# MySQL connection
engine = create_engine("mysql+pymysql://root:Root%40123@localhost/imdb")

# Load data into MySQL
df.to_sql("movies", con=engine, if_exists="replace", index=False)

print("Data loaded successfully into MySQL!")