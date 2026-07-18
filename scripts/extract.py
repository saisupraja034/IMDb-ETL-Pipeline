import pandas as pd

# Read the IMDb dataset
df = pd.read_csv("data/imdb_top_1000.csv")

# Display the first 5 rows
print("First 5 Rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display dataset shape
print("\nRows and Columns:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)
