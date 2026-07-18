-- Top 10 Highest Rated Movies
SELECT Series_Title, IMDB_Rating
FROM movies
ORDER BY IMDB_Rating DESC
LIMIT 10;

-- Movies Released Per Year
SELECT Released_Year, COUNT(*) AS Total_Movies
FROM movies
GROUP BY Released_Year
ORDER BY Released_Year;

-- Top Directors
SELECT Director, COUNT(*) AS Movies
FROM movies
GROUP BY Director
ORDER BY Movies DESC
LIMIT 10;

-- Average IMDb Rating by Certificate
SELECT Certificate, AVG(IMDB_Rating) AS Avg_Rating
FROM movies
GROUP BY Certificate;

-- Top Genres
SELECT Genre, COUNT(*) AS Movies
FROM movies
GROUP BY Genre
ORDER BY Movies DESC;