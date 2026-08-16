import json
import os

FILENAME = "library.json"

def load_library():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_library(library):
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(library, file, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Помилка збереження: {e}")

def add_book(library):
    print("\n--- Додавання книги ---")
    title = input("Назва книги: ").strip()
    author = input("Автор: ").strip()
    
    while True:
        try:
            year = int(input("Рік видання: "))
            break
        except ValueError:
            print("Введіть числове значення для року!")

    genre = input("Жанр: ").strip()

    new_id = str(max([int(k) for k in library.keys()], default=0) + 1)

    library[new_id] = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }

    save_library(library)
    print(f"✅ Книгу успішно додано з ID: {new_id}")

def view_all_books(library):
    print("\n--- Усі книги ---")
    if not library:
        print("Бібліотека порожня")
        return

    for book_id, info in library.items():
        print(f"ID: {book_id}")
        print(f"Назва: {info['title']}")
        print(f"Автор: {info['author']}")
        print(f"Рік видання: {info['year']}")
        print(f"Жанр: {info['genre']}")
        print("-" * 20)

def delete_book(library):
    print("\n--- Видалення книги ---")
    book_id = input("Введіть ID книги: ").strip()

    if book_id in library:
        del library[book_id]
        save_library(library)
        print("✅ Книгу успішно видалено.")
    else:
        print("❌ Книгу не знайдено")

def search_by_author(library):
    print("\n--- Пошук за автором ---")
    author = input("Введіть ім'я автора: ").strip().lower()
    found = False

    for book_id, info in library.items():
        if author in info["author"].lower():
            print(f"\nID: {book_id} | Назва: {info['title']} | Рік: {info['year']} | Жанр: {info['genre']}")
            found = True

    if not found:
        print("❌ Книг цього автора не знайдено")

def main():
    library = load_library()

    while True:
        print("\n--- Бібліотека книг ---")
        print("1. Додати книгу")
        print("2. Переглянути всі книги")
        print("3. Видалити книгу")
        print("4. Знайти книгу за автором")
        print("5. Вийти")

        choice = input("Оберіть пункт (1-5): ").strip()

        if choice == "1":
            add_book(library)
        elif choice == "2":
            view_all_books(library)
        elif choice == "3":
            delete_book(library)
        elif choice == "4":
            search_by_author(library)
        elif choice == "5":
            print("\nДо побачення!")
            break
        else:
            print("❌ Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()