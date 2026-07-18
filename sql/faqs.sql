SELECT Series_Title, IMDB_Rating
FROM movies
ORDER BY IMDB_Rating DESC
LIMIT 10;
SELECT Director, COUNT(*) AS Total_Movies
FROM movies
GROUP BY Director
ORDER BY Total_Movies DESC
LIMIT 10;
SELECT Series_Title, Gross
FROM movies
ORDER BY Gross DESC
LIMIT 10;
SELECT COUNT(*) AS Total_Movies
FROM movies
WHERE Released_Year > 2010;
SELECT AVG(IMDB_Rating) AS Average_Rating
FROM movies;