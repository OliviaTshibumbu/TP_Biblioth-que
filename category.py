from book import Book


class Category:
    
    def __init__(self, name, books):
        if not name:
            raise ValueError("Le nom de la catégorie ne doit pas être vide.")
        self.name = name.strip()
        self.books = books

    def available_books(self):
        return [book for book in self.books if book.available]

    def borrow(self, title):
        for book in self.books:
            if book.title == title:
                if not book.available:
                    raise Exception(f"Le livre '{title}' est déjà emprunté.")
                book.available = False
                return
        raise Exception(f"Le livre '{title}' n'existe pas dans cette catégorie.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.available = True
                return
        raise Exception(f"Le livre '{title}' n'existe pas.")
