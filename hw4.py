class Book:
    def __init__(self, title, auth):
        self.title = title
        self.auth = auth

    def __eq__(self, oth):
        return self.title == oth.title
    
b1 = Book("Harry Potter", "Rowling")
b2 = Book("Harry Potter 2", "Rowling")

print(b1 == b2)