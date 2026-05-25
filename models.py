class Book:
    def __init__(self, author: str, title: str, rating: int, read_date: str):
        self.author = author.strip()
        self.title = title.strip()
        self.rating = int(rating)
        self.read_date = read_date.strip()

    def to_dict(self) -> dict:
        return {
            "author": self.author,
            "title": self.title,
            "rating": self.rating,
            "read_date": self.read_date
        }
