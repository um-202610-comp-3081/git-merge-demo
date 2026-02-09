class Book:
    def __init__(self, title, author, status):
        self.title = title
        self.author = author
        self.status = status

    def __str__(self):
        if self.status == "Available":
            avail = "✓"
        else:
            avail = "✗"
        return f"{avail} {self.title} by {self.author}"


b1 = Book("Harry Potter", "J.K. Rowling", "Available")
print(b1)
b2 = Book("The Hunger Games", "Suzanne Collins", "Checked out")
print(b2)
