# %%
from database import SessionLocal
from models import Movie,Rating,Tag,Link

db = SessionLocal()

# %%
#Teste de recuperation de quelques films 
movies = db.query(Movie).limit(10).all()

for movie in movies:
    print(f"ID :{movie.movieId},Titre : {movie.title}, Genre :{movie.genres}, Lien:{movie.link}")
# %%
# teste de la recuperation des film du genre action 
action_movies =db.query(Movie).filter(Movie.genres.like("Action")).all()

for movie in action_movies:
    print(f"ID :{movie.movieId}, Titre :{movie.title}, Genre : {movie.genres}")

else:
    print("No action movies found")
# %%
#Teste de la erecuperation de certaines evaluation 
rating_movies = db.query(Rating).limit(5).all()

for rating in rating_movies:
    print(f"User ID :{rating.userId}, Movie ID : {rating.movieId},Note :{rating.rating}")



# %%
#  Recuperation des films dont la note est >=  a 4 
# hight_tated_movies = (
#     db.query(Movie.title, Rating.rating)
#     .join(Rating)
#     .filter(Rating.rating >= 4)
#     .limit(5)
#     .all()
# )
# print(hight_tated_movies)

# for title, rating in hight_tated_movies:
#     print(title,rating)


hight_tated_movies = (
    db.query(Movie.title, Rating.rating)
    .join(Rating)
    .filter(Rating.rating >= 4, Movie.movieId == Rating.movieId)
    .limit(5)
    .all()
)
print(hight_tated_movies)

for title, rating in hight_tated_movies:
    print(title,rating)


# recuperation des tags associers aux films
tags = db.query(Tag).limit(5).all()

for tag in tags:
    print(f"User ID :{tag.userId}, Movie ID: {tag.movieId},Tag: {tag.tag}")


# Recuperation des liens 
links = db.query(Link).limit(5).all()

for link in links:
    print(f"Movie ID : {link.movieId},  IMBD ID : {link.imdbId}, TMDB ID :{link.imdbId}")

#Fermeture de la session
db.close
