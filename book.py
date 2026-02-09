class Book:
    def __init__(self, title, author, rating, status):
        self.title = title
        self.author = author
        if 1 <= int(rating) <= 5:
            self.rating = int(rating)
        else:
            raise ValueError("rating must be between 1 and 5")
        self.status = status

    def __str__(self):
        if self.status == "Available":
            avail = "✓"
        else:
            avail = "✗"
        return f"{avail} {self.title} by {self.author} ({'★' * self.rating})"


b1 = Book("Harry Potter", "J.K. Rowling", 5, "Available")
print(b1)
b2 = Book("The Hunger Games", "Suzanne Collins", 3.5, "Checked out")
print(b2)
