class Book:
    def __init__(self, title, author, rating):
        self.title = title
        self.author = author
        if 1 <= int(rating) <= 5:
            self.rating = int(rating)
        else:
            raise ValueError("rating must be between 1 and 5")

    def __str__(self):
        return f"{self.title} by {self.author} ({'★' * self.rating})"


b1 = Book("Harry Potter", "J.K. Rowling", 5)
print(b1)
