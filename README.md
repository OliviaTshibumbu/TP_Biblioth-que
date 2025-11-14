README — Gestion d’une Bibliothèque Numérique

PRÉSENTATION DU PROJET
-----------------------

1. book.py — Classe Book
--------------------------
Représente un livre individuel.
Attributs : title, author, year, available

Le constructeur valide les données :
- année convertie en entier,
- disponible converti en booléen,
- titres et auteurs nettoyés.

En cas de données invalides, une exception est levée.

2. category.py — Classe Category
-------------------------------------
Regroupe les livres par catégorie (Roman, Théâtre, etc.).
Fonctionnalités :
- lister les livres disponibles,
- emprunter un livre,
- rendre un livre.

Des exceptions sont levées si un livre est déjà emprunté
ou s’il n’existe pas dans la catégorie.

3. library.py — Classe Library
-------------------------------------
Coordonne toutes les catégories de la bibliothèque.
Elle reçoit une liste de catégories .

Fonctionnalités :
- emprunter un livre via son nom et sa catégorie,
- rendre un livre,
- compter le total de livres disponibles.

4. main.py — Programme principal
-------------------------------------
Rôles :
- charger et nettoyer le fichier books.csv,
- créer les objets Book, Category puis Library,

Le programme :
-------------
- retire les espaces inutiles (strip),
- convertit l’année en entier,
- convertit yes/no en booléen,
- ignore les lignes invalides du CSV,
- regroupe les livres par catégorie.

Le programme réalise les actions suivantes :
-------------------------------------------

1. Affiche le nombre total de livres disponibles.
2. Emprunte un livre dans une catégorie.
3. Tente de réemprunter le même livre (erreur attendue).
4. Rend le livre.
5. Réaffiche le total de livres disponibles.