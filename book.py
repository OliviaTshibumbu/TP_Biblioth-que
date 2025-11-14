class Book:
    
    def __init__(self, title, author, year, available):
        if not title or not author:
            raise ValueError("Le titre et l'auteur ne doivent pas être vides.")
        if not isinstance(year, int):
            raise ValueError("L'année doit être un entier.")
        if not isinstance(available, bool):
            raise ValueError("Le statut de disponibilité doit être un booléen.")

        self.title = title.strip()
        self.author = author.strip()
        self.year = year
        self.available = available
