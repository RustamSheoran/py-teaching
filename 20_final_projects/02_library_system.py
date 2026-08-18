# An OOP based library system.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

class Library:
    def __init__(self):
        self.books = []
        
    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book.title}")
        
    def show_books(self):
        for b in self.books:
            status = "Borrowed" if b.is_borrowed else "Available"
            print(f"[{status}] {b.title} by {b.author}")
            
    def borrow_book(self, title):
        for b in self.books:
            if b.title == title:
                if not b.is_borrowed:
                    b.is_borrowed = True
                    print(f"You borrowed: {title}")
                    return
                else:
                    print("Sorry, it is already borrowed.")
                    return
        print("Book not found.")

lib = Library()
lib.add_book(Book("Harry Potter", "J.K. Rowling"))
lib.add_book(Book("Lord of the Rings", "J.R.R. Tolkien"))

while True:
    print("\n1. Show Books | 2. Borrow Book | 3. Exit")
    choice = input("> ")
    if choice == '1':
        lib.show_books()
    elif choice == '2':
        lib.borrow_book(input("Book Title: "))
    elif choice == '3':
        break
