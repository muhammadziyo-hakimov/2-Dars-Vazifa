class Library:
    def __init__(self, books:list):
        self.books = books

    def add_b(self, book:str):
        if not book in self.books:
            self.books.append(book)
        else:
            print("Bu kitob ro'yxatta bor")

    def rem_b(self, book):
        if book in self.books:
            self.books.remove(book)
        else:
            print("Bu kitob o'zi ro'yxatta yo'q!")

    def find(self, s):
        for i in self.books:
            if s.lower() in i.lower():
                print(i)

    


l1 = Library(["Harry Potter", "Henry", "Widow", "Bird", 'Banana', "Kiwi"])

l1.add_b('Margarita')
l1.rem_b("Salom")

l1.find('r')