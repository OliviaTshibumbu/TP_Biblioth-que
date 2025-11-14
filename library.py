from category import Category


class Library:

    def __init__(self, categories):
        self.categories = categories

    def total_available(self):     
        return sum(len(cat.available_books()) for cat in self.categories)

    def borrow_book(self, category_name, title):
        for cat in self.categories:
            if cat.name == category_name:
                cat.borrow(title)
                return
        raise Exception(f"La catégorie '{category_name}' n'existe pas.")

    def return_book(self, category_name, title):
        for cat in self.categories:
            if cat.name == category_name:
                cat.return_book(title)
                return
        raise Exception(f"La catégorie '{category_name}' n'existe pas.")
