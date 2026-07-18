import requests

api_key = "1dbebc16"

movie = "Inception"

url = f"http://www.omdbapi.com/?apikey={api_key}&t={movie}"

response = requests.get(url)

data = response.json()

print("Movie:", data["Title"])
print("Year:", data["Year"])
print("Genre:", data["Genre"])
print("Director:", data["Director"])
print("IMDB Rating:", data["imdbRating"])