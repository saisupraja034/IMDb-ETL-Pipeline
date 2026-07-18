# 🎬 IMDb ETL Pipeline

An end-to-end ETL (Extract, Transform, Load) project built using Python, MySQL, SQL, Pandas, Matplotlib, and GitHub Actions. This project demonstrates how to extract movie data, clean and transform it, load it into a MySQL database, perform SQL analysis, generate visualizations, and automate the ETL workflow.

---

## 📌 Project Overview

This project uses the IMDb Top 1000 Movies dataset to perform data analysis through an ETL pipeline.

The workflow includes:
- Extracting movie data from a CSV file
- Cleaning and transforming the dataset using Pandas
- Loading the cleaned data into MySQL
- Running SQL queries for business insights
- Creating visualizations using Matplotlib
- Fetching movie details using the OMDb API
- Automating the Extract and Transform stages using GitHub Actions

---

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- MySQL
- SQLAlchemy
- PyMySQL
- Requests (OMDb API)
- SQL
- Git
- GitHub
- GitHub Actions

---

## 📂 Project Structure

```
IMDb-ETL-Pipeline/
│
├── .github/
│   └── workflows/
│       └── etl.yml
│
├── data/
│   ├── imdb_top_1000.csv
│   └── imdb_cleaned.csv
│
├── graphs/
│   ├── visualize.py
│   ├── top10_movies.png
│   ├── top_directors.png
│   ├── certificate_pie.png
│   └── movies_per_year.png
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── api_fetch.py
│
├── sql/
│   ├── queries.sql
│   └── faqs.sql
│
├── README.md
├── requirements.txt
└── main.py
```

---

## 🔄 ETL Workflow

### 1. Extract
- Reads the IMDb Top 1000 dataset
- Displays dataset information
- Checks rows, columns, and data types

### 2. Transform
- Removes duplicate records
- Handles missing values
- Cleans and formats the dataset
- Saves the cleaned data

### 3. Load
- Connects to MySQL
- Creates the `movies` table
- Loads the cleaned dataset into the database

---

## 📊 Data Analysis

The project answers questions such as:

- Top 10 Highest Rated Movies
- Top Directors by Number of Movies
- Highest Grossing Movies
- Average IMDb Rating
- Movies Released by Year

---

## 📈 Visualizations

The project generates the following charts:

- Top 10 Highest Rated Movies
- Top Directors
- Movies by Certificate
- Movies Released Per Year

---

## 🌐 API Integration

The project integrates the **OMDb API** to fetch movie information using Python Requests.

Example:

- Movie Title
- Year
- Genre
- Director
- IMDb Rating
- Plot Summary

---

## ⚙️ GitHub Actions

GitHub Actions is used to automate the ETL workflow.

The workflow automatically:

- Installs project dependencies
- Runs the Extract script
- Runs the Transform script

**Note:** The Load step is executed locally because it requires access to a local MySQL server.

---

## ▶️ How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the complete ETL pipeline

```bash
python main.py
```
## 📈 Sample Visualizations

### Top 10 Highest Rated Movies
![Top 10 Movies](graphs/top10_movies.png)

### Top Directors
![Top Directors](graphs/top_directors.png)

### Movies by Certificate
![Certificate](graphs/certificate_pie.png)

### Movies Released Per Year
![Movies Per Year](graphs/movies_per_year.png)

## 📷 Output

The project generates:

- Cleaned IMDb dataset
- SQL analysis results
- Graphs in the `graphs/` folder
- MySQL database table

---

## 👩‍💻 Author

**Sai Supraja Patil**

GitHub: https://github.com/saisupraja034

---

## ⭐ Future Improvements

- Deploy the database to a cloud MySQL server
- Build an interactive dashboard using Streamlit or Power BI
- Schedule automated ETL jobs
- Add advanced analytics and machine learning models