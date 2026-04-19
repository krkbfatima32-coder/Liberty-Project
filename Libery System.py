class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"Title: {self.title} | Author: {self.author} | Status: {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Success: '{book.title}' has been added.")

    def remove_book(self, title):
        original_count = len(self.books)
        self.books = [b for b in self.books if b.title.lower() != title.lower()]
        if len(self.books) < original_count:
            print(f"Done: '{title}' has been removed.")
        else:
            print(f"Error: '{title}' not found.")

    def search_book(self, title):
        for b in self.books:
            if b.title.lower() == title.lower():
                print(f"Found: {b}")
                return
        print(f"Result: '{title}' not found.")

    def display_books(self):
        if not self.books:
            print("The library is currently empty.")
        else:
            print("\n--- Library Inventory ---")
            for b in self.books:
                print(b)

    def borrow_book(self, title):
        for b in self.books:
            if b.title.lower() == title.lower():
                if not b.is_borrowed:
                    b.is_borrowed = True
                    print(f"Success: You have borrowed '{title}'.")
                else:
                    print(f"Sorry: '{title}' is already borrowed.")
                return
        print(f"Error: '{title}' is not in our records.")

    def return_book(self, title):
        for b in self.books:
            if b.title.lower() == title.lower():
                if b.is_borrowed:
                    b.is_borrowed = False
                    print(f"Success: Thank you for returning '{title}'.")
                else:
                    print(f"Note: '{title}' was not marked as borrowed.")
                return
        print(f"Error: Could not return '{title}'. Check the title again.")

# --- Testing the System ---
my_library = Library()

# 1. Adding Books
my_library.add_book(Book("Python Basics", "Malak", "101"))
my_library.add_book(Book("Data Science", "Alice", "102"))

# 2. Displaying Books
my_library.display_books()

# 3. Borrowing a Book
my_library.borrow_book("Python Basics")

# 4. Final Status
my_library.display_books()
