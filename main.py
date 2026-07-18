import os

print("Starting IMDb ETL Pipeline...")

os.system("python scripts/extract.py")
os.system("python scripts/transform.py")
os.system("python scripts/load.py")
os.system("python scripts/api_fetch.py")

print("ETL Pipeline Completed Successfully!")