import json
from models import Movie


def add_movie(movies, movie_id, title, genre, rating):
    noviy_film = Movie(movie_id, title, genre, rating)
    movies.append(noviy_film)
    return noviy_film


def get_all_movies(movies):
    return movies


def filter_by_genre(movies, genre):
    result = []
    for film in movies:
        if film.genre == genre:
            result.append(film)
    return result


def filter_by_rating(movies, min_rating):
    result = []
    for film in movies:
        if film.rating >= min_rating:
            result.append(film)
    return result


def save_to_file(movies, filename="data.json"):
    spisok_slovarey = []
    for film in movies:
        spisok_slovarey.append(film.to_dict())

    f = open(filename, "w", encoding="utf-8")
    json.dump(spisok_slovarey, f, ensure_ascii=False, indent=4)
    f.close()


def load_from_file(filename="data.json"):
    movies = []
    try:
        f = open(filename, "r", encoding="utf-8")
        data = json.load(f)
        f.close()

        for odin_film in data:
            film_obj = Movie(odin_film["id"], odin_film["title"], odin_film["genre"], odin_film["rating"])
            movies.append(film_obj)
    except:
        pass

    return movies