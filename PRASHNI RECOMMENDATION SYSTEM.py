# Simple Movie Recommendation System

movies = [
    {"name": "Inception", "genre": "Sci-Fi"},
    {"name": "Interstellar", "genre": "Sci-Fi"},
    {"name": "The Matrix", "genre": "Sci-Fi"},
    {"name": "Avengers: Endgame", "genre": "Action"},
    {"name": "John Wick", "genre": "Action"},
    {"name": "The Dark Knight", "genre": "Action"},
    {"name": "Titanic", "genre": "Romance"},
    {"name": "The Notebook", "genre": "Romance"},
    {"name": "La La Land", "genre": "Romance"},
    {"name": "The Conjuring", "genre": "Horror"},
    {"name": "Insidious", "genre": "Horror"},
    {"name": "Annabelle", "genre": "Horror"},
]

print("===== Movie Recommendation System =====")
print("Available Genres:")
print("Sci-Fi, Action, Romance, Horror")

genre = input("\nEnter your favorite genre: ").strip()

recommendations = []

for movie in movies:
    if movie["genre"].lower() == genre.lower():
        recommendations.append(movie["name"])

if recommendations:
    print("\nRecommended Movies:")
    for movie in recommendations:
        print("-", movie)
else:
    print("\nSorry! No recommendations found for that genre.")