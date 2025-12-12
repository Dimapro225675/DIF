import pytest
import json
import os
import tempfile
from logic import load_movies, save_movies, add_movie, mark_watched, find_by_year


def test_load_movies_empty():
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp:
        tmp_path = tmp.name

    os.unlink(tmp_path)

    result = load_movies(tmp_path)
    assert result == []

    with open(tmp_path, 'w') as f:
        f.write('')

    result = load_movies(tmp_path)
    assert result == []

    os.unlink(tmp_path)


def test_add_movie():
    # Пустой список
    movies = []
    new_movies = add_movie(movies, "New Movie", 2023)

    assert len(new_movies) == 1
    assert new_movies[0]['title'] == "New Movie"
    assert new_movies[0]['year'] == 2023
    assert new_movies[0]['id'] == 1
    assert new_movies[0]['watched'] is False

    movies = [
        {"id": 1, "title": "Movie 1", "year": 2020, "watched": False},
        {"id": 3, "title": "Movie 3", "year": 2021, "watched": True}
    ]

    new_movies = add_movie(movies, "Movie 4", 2022)

    assert len(new_movies) == 3
    assert new_movies[2]['id'] == 4  # max(1, 3) + 1 = 4
    assert new_movies[2]['title'] == "Movie 4"


def test_mark_watched():
    movies = [
        {"id": 1, "title": "Movie 1", "year": 2020, "watched": False},
        {"id": 2, "title": "Movie 2", "year": 2021, "watched": False},
        {"id": 3, "title": "Movie 3", "year": 2022, "watched": True}
    ]

    updated = mark_watched(movies, 2)

    assert updated[0]['watched'] is False
    assert updated[1]['watched'] is True
    assert updated[2]['watched'] is True

    updated = mark_watched(movies, 99)
    assert updated == movies


def test_find_by_year():
    movies = [
        {"id": 1, "title": "Movie 1", "year": 2020, "watched": False},
        {"id": 2, "title": "Movie 2", "year": 2020, "watched": True},
        {"id": 3, "title": "Movie 3", "year": 2021, "watched": False}
    ]

    result = find_by_year(movies, 2020)
    assert len(result) == 2
    assert all(movie['year'] == 2020 for movie in result)

    result = find_by_year(movies, 1999)
    assert len(result) == 0

    assert len(movies) == 3


def test_save_and_load():
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp:
        tmp_path = tmp.name

    test_movies = [
        {"id": 1, "title": "Test 1", "year": 2020, "watched": False},
        {"id": 2, "title": "Test 2", "year": 2021, "watched": True}
    ]

    save_movies(tmp_path, test_movies)

    assert os.path.exists(tmp_path)

    loaded = load_movies(tmp_path)
    assert len(loaded) == 2
    assert loaded[0]['title'] == "Test 1"
    assert loaded[1]['watched'] is True

    os.unlink(tmp_path)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
