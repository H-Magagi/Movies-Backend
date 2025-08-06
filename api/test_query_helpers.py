# %%
from database import SessionLocal
from query_helpers import *


# %%
# Créer une session
db = SessionLocal()

# %%
# Tester la récupération de films

movies = get_movies(db, limit=5, genre="Comedy")

for movie in movies:
    print(f"ID: {movie.movieId}, Titre: {movie.title}, Genres: {movie.genres}")

# %%
# test des fonction analytiques
n_movies = get_movie_count(db)
print(f"Nombre total de films: {n_movies}") 

n_evaluatin = get_rating_count(db)
print(f"Nombre total d'évaluations: {n_evaluatin}" )

