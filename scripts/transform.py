import pandas as pd

# Read dataset
df = pd.read_csv("data/imdb_top_1000.csv")

# Display missing values
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values

# Certificate -> Unknown
df["Certificate"] = df["Certificate"].fillna("Unknown")

# Meta_score -> Average
df["Meta_score"] = df["Meta_score"].fillna(df["Meta_score"].mean())

# Gross -> Not Available
df["Gross"] = df["Gross"].fillna("Not Available")

# Save cleaned dataset
df.to_csv("data/imdb_cleaned.csv", index=False)

print("\nData cleaned successfully!")
print("Cleaned dataset saved as imdb_cleaned.csv")