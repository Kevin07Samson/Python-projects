import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇

response = requests.get(url="https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
web_page = response.text
#print(web_page)

soup = BeautifulSoup(web_page,'html.parser')
all_movies = soup.find_all(name="h3",class_="title")
#print(all_movies)

movie_titles = [movie.getText() for movie in all_movies]
movie_titles.reverse()
import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇

response = requests.get(url="https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
web_page = response.text
#print(web_page)

soup = BeautifulSoup(web_page,'html.parser')
all_movies = soup.find_all(name="h3",class_="title")
#print(all_movies)

movie_titles = [movie.getText() for movie in all_movies]
movie_titles.reverse()

with open("movies.txt",mode="w") as file:
    file.write("\n".join(movie_titles))


