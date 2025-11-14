import csv
from book import Book
from category import Category
from library import Library


def load_books_from_csv(file_path):
    books_by_category = {}

    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=';')
        for row in reader:
            try:
                category = row['Catégorie'].strip()
                title = row['Titre'].strip()
                author = row['Auteur'].strip()
                year = int(row['Année'])
                available = row['Disponible'].strip().lower() == 'yes'

                book = Book(title, author, year, available)

                if category not in books_by_category:
                    books_by_category[category] = []
                books_by_category[category].append(book)
            except Exception:
                continue

    return books_by_category


def main():
    try:
        books_by_category = load_books_from_csv("books.csv")
        categories = [Category(name, books)
                      for name, books in books_by_category.items()]
        library = Library(categories)

        print("Total de livres disponibles :", library.total_available())

        library.borrow_book("Roman", "Madame Bovary")
        print("Après emprunt :", library.total_available())

        try:
            library.borrow_book("Roman", "Madame Bovary")
        except Exception as e:
            print("Erreur attendue :", e)

        library.return_book("Roman", "Madame Bovary")
        print("Après retour :", library.total_available())

    except FileNotFoundError:
        print("Erreur : le fichier books.csv est introuvable.")
    except Exception as e:
        print("Une erreur est survenue :", e)


if __name__ == "__main__":
    main()
