# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 3 | Question: 3.3
from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not self.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def search(self, keyword):
        keyword = keyword.lower()
        return [book for book in self.catalog.values()
                if keyword in book.title.lower() or keyword in book.author.lower()]

    def issue_book(self, book, member):
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed_books) >= 3:
            raise ValueError("Member has reached the borrowing limit.")
        member.borrowed_books.append((book, date.today()))
        book.available = False
        self.transactions.append(f"Issued {book.title} to {member.name}")

    def return_book(self, book, member):
        record = next((item for item in member.borrowed_books if item[0] == book), None)
        if record is None:
            raise ValueError("This member did not borrow that book.")
        days_borrowed = (date.today() - record[1]).days
        late_days = max(0, days_borrowed - self.default_loan_days)
        member.fine_balance += late_days * 5
        member.borrowed_books.remove(record)
        book.available = True
        self.transactions.append(f"Returned {book.title} by {member.name}; fine ₹{late_days * 5}")

library = Library()
member = Member(input("Member name: "))
library.add_book(Book("1234567890", "Python Programming", "A. Author"))
library.add_book(Book("1234567891", "Data Science Basics", "B. Author"))

while True:
    choice = input("\n1.Search 2.Issue 3.Return 4.Transaction log 0.Exit: ")
    try:
        if choice == "0":
            break
        elif choice == "1":
            for book in library.search(input("Title/author keyword: ")):
                print(book.isbn, book.title, book.author, "Available:", book.available)
        elif choice == "2":
            book = library.catalog[input("ISBN: ")]
            library.issue_book(book, member)
            print("Book issued.")
        elif choice == "3":
            book = library.catalog[input("ISBN: ")]
            library.return_book(book, member)
            print("Book returned. Fine balance:", member.fine_balance)
        elif choice == "4":
            print(*library.transactions, sep="\n")
        else:
            print("Invalid menu choice.")
    except (KeyError, ValueError) as error:
        print("Error:", error)
