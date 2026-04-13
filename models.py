class Movie:
    def __init__(self, movie_id, title, genre, rating):
        self.id = movie_id
        self.title = title
        self.genre = genre
        self.rating = rating

    def __str__(self):
        return "ID: " + str(self.id) + " | " + self.title + " | " + self.genre + " | Рейтинг: " + str(self.rating)

    def to_dict(self):
        slovar = {
            "id": self.id,
            "title": self.title,
            "genre": self.genre,
            "rating": self.rating
        }
        return slovar