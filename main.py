from services import add_movie, get_all_movies, filter_by_genre, filter_by_rating, save_to_file, load_from_file


def get_next_id(movies):
    if len(movies) == 0:
        return 1

    samiy_bolshoy = 0
    for film in movies:
        if film.id > samiy_bolshoy:
            samiy_bolshoy = film.id

    return samiy_bolshoy + 1


def main():
    vse_filmi = load_from_file()

    while True:
        print("")
        print("========================================")
        print("            КАТАЛОГ ФИЛЬМОВ")
        print("========================================")
        print("1. Добавить фильм")
        print("2. Показать все фильмы")
        print("3. Найти по жанру")
        print("4. Фильтр по рейтингу")
        print("5. Сохранить")
        print("0. Выход")
        print("----------------------------------------")

        vibor = input("выберите действие: ")

        if vibor == "1":
            nazvanie = input("введите название: ")
            zhanr = input("введите жанр: ")

            try:
                reyting = float(input("введите рейтинг (1-10): "))
                if reyting < 1 or reyting > 10:
                    print("рейтинг должен быть от 1 до 10!")
                    continue
            except:
                print("надо число!")
                continue

            noviy_id = get_next_id(vse_filmi)
            add_movie(vse_filmi, noviy_id, nazvanie, zhanr, reyting)
            print("фильм '" + nazvanie + "' добавлен!")

        elif vibor == "2":
            print("\nВСЕ ФИЛЬМЫ:")
            if len(vse_filmi) == 0:
                print("  список пустой тут")
            else:
                for film in vse_filmi:
                    print("  " + str(film))

        elif vibor == "3":
            zhanr = input("введите жанр: ")
            naydeno = filter_by_genre(vse_filmi, zhanr)
            print("\nфильмы в жанре '" + zhanr + "':")
            if len(naydeno) == 0:
                print("  ничего не найдено")
            else:
                for film in naydeno:
                    print("  " + str(film))

        elif vibor == "4":
            try:
                min_reyting = float(input("введите минимальный рейтинг: "))
            except:
                print("надо ввести число!")
                continue

            otsortirovano = filter_by_rating(vse_filmi, min_reyting)
            print("\nфильмы с рейтингом >= " + str(min_reyting) + ":")
            if len(otsortirovano) == 0:
                print("  ничего не найдено")
            else:
                for film in otsortirovano:
                    print("  " + str(film))

        elif vibor == "5":
            save_to_file(vse_filmi)
            print("сохранено в data.json!")

        elif vibor == "0":
            save_to_file(vse_filmi)
            print("пока-пока!")
            break

        else:
            print("такого нет")


if __name__ == "__main__":
    main()