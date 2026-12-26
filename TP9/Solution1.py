class Book:
    def __init__(self, title, author, ISBN):
        self.title = title
        self.author = author
        self.ISBN = ISBN
        self.is_available = True

    def __str__(self):
        return f"'{self.title}' by {self.author} (ISBN: {self.ISBN})"


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        # Object relationship: saves the Book objects this member borrowed
        self.borrowed_books = []


class Library:
    def __init__(self):
        # Aggregation: holds existing Book objects
        self.books = []
        # Aggregation: holds existing Member objects
        self.members = []

    def add_book(self, book):
        # Aggregation: adds an existing Book to the library
        self.books.append(book)

    def add_member(self, member):
        # Aggregation: adds an existing Member to the library
        self.members.append(member)

    # Object relationship: connects a Book object and a Member object
    def borrow_book(self, book, member):
        if book not in self.books:
            print("This book doesn't exist in our library.")
            return
        if member not in self.members:
            print("You haven't registered yet.")
            return
        if not book.is_available:
            print(f"{book.title} is currently checked out.")
            return

        book.is_available = False
        # Object relationship: saves the Book inside the Member object
        member.borrowed_books.append(book)

    # Object relationship: connects a Book object and a Member object
    def return_book(self, book, member):
        if book in member.borrowed_books:
            book.is_available = True
            # Object relationship: removes the Book from the Member object
            member.borrowed_books.remove(book)
        else:
            print(f"{member.name} didn't borrow this book.")

    def available_book(self):
        available = [book for book in self.books if book.is_available]

        if not available:
            print("No book is available.")
            return

        for book in available:
            print(f"- {book}")


# Test data
library = Library()

b1 = Book("1984", "George Orwell", "978-0451524935")
b2 = Book("Clean Code", "Robert C. Martin", "978-0132350884")
b3 = Book("Dune", "Frank Herbert", "978-0441172719")
b_unlisted = Book("Unknown Book", "Anonymous", "000-0000000000")

m1 = Member("Sokha", "M001")
m2 = Member("Dara", "M002")
m_guest = Member("Vanna", "M999")

# Aggregation: adds existing Books and Members to Library
library.add_book(b1)
library.add_book(b2)
library.add_book(b3)
library.add_member(m1)
library.add_member(m2)

print("=== 1. Initial Available Books ===")
library.available_book()

print("\n=== 2. Borrow & Edge Cases ===")
# Object relationship: Member borrows Book
library.borrow_book(b1, m1)
library.borrow_book(b1, m2)
library.borrow_book(b_unlisted, m1)
library.borrow_book(b2, m_guest)

print("\n=== 3. Available Books After Borrowing '1984' ===")
library.available_book()

print("\n=== 4. Borrow Remaining Books (Empty Catalog Test) ===")
library.borrow_book(b2, m1)
library.borrow_book(b3, m2)
library.available_book()

print("\n=== 5. Return & Edge Cases ===")
# Object relationship: Member returns Book
library.return_book(b1, m2)
library.return_book(b1, m1)

print("\n=== 6. Available Books After Returning '1984' ===")
library.available_book()
