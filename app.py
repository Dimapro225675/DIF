from logic import load_movies, save_movies, add_movie, mark_watched, find_by_year

DATA_FILE = "movies.json"


def display_movies(movies: list[dict]) -> None:
    if not movies:
        print("Список фильмов пуст")
        return

    print("\nСписок фильмов:")
    for movie in movies:
        status = "да" if movie['watched'] else "нет"
        print(f"ID: {movie['id']:3}  {movie['title']:30}  "
              f"Год: {movie['year']}  Просмотрен: {status}")


def main():
    movies = load_movies(DATA_FILE)

    while True:
        print("\nКаталог фильмов")
        print("1. Показать все фильмы")
        print("2. Добавить фильм")
        print("3. Отметить фильм как просмотренный")
        print("4. Найти фильмы по году")
        print("0. Выход")


        choice = input("\nВыберите пункт:")

        if choice == "1":
            display_movies(movies)

        elif choice == "2":
            print("\nДобавление нового фильма:")
            title = input("Введите название фильма:").strip()
            if not title:
                print("Название не может быть пустым")
                continue

            try:
                year = int(input("Введите год выпуска: "))
                if year < 1900 or year > 2030:
                    print("Год должен быть в диапазоне 1900-2030")
                    continue
            except ValueError:
                print("Используйте числа")
                continue

            movies = add_movie(movies, title, year)
            save_movies(DATA_FILE, movies)
            print(f"Фильм '{title}' успешно добавлен")

        elif choice == "3":
            display_movies(movies)
            if movies:
                try:
                    movie_id = int(input("\nВведите ID фильма для отметки как просмотренный:"))
                    original_count = sum(1 for m in movies if m['watched'])
                    movies = mark_watched(movies, movie_id)
                    new_count = sum(1 for m in movies if m['watched'])

                    if new_count > original_count:
                        save_movies(DATA_FILE, movies)
                        print("Фильм отмечен как просмотренный")
                    else:
                        print("Фильм с таким ID не найден")
                except ValueError:
                    print("Используйте числа")

        elif choice == "4":
            try:
                year = int(input("Введите год для поиска:"))
                found_movies = find_by_year(movies, year)

                if found_movies:
                    print(f"\nНайдено {len(found_movies)} фильм {year} года:")
                    display_movies(found_movies)
                else:
                    print(f"Фильмы {year} года не найдены")
            except ValueError:
                print("Используйте числа")

        elif choice == "0":
            save_movies(DATA_FILE, movies)
            print("\nДо свидания!")
            break

        else:
            print("Неверный пункт меню.")



if __name__ == "__main__":
    main()
