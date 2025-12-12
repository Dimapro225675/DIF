import json
import os


def load_movies(path: str) -> list[dict]:
    try:
        if not os.path.exists(path):
            return []

        with open(path, 'r', encoding='utf-8') as file:
            movies = json.load(file)
            if isinstance(movies, list):
                return movies
            else:
                return []
    except (json.JSONDecodeError, IOError):
        return []


def save_movies(path: str, movies: list[dict]) -> None:
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(movies, file, ensure_ascii=False, indent=2)


def add_movie(movies: list[dict], title: str, year: int) -> list[dict]:
    if not movies:
        new_id = 1
    else:
        max_id = max(movie.get('id', 0) for movie in movies)
        new_id = max_id + 1

    new_movie = {
        "id": new_id,
        "title": title,
        "year": year,
        "watched": False
    }

    return movies + [new_movie]


def mark_watched(movies: list[dict], movie_id: int) -> list[dict]:
    result = []
    for movie in movies:
        if movie['id'] == movie_id:
            updated_movie = movie.copy()
            updated_movie['watched'] = True
            result.append(updated_movie)
        else:
            result.append(movie)

    return result


def find_by_year(movies: list[dict], year: int) -> list[dict]:
    return [movie for movie in movies if movie['year'] == year]
