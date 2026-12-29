import json
from datetime import date
from pathlib import Path

from book import Book
from member import Member
from loan import Loan


DATA_FILE = Path(__file__).with_name("data.json")


class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []
        self.load_data()

    def load_data(self):
        try:
            if not DATA_FILE.exists():
                self.save_data()
                return

            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)

            self.books = [Book.from_dict(item) for item in data.get("books", [])]
            self.members = [Member.from_dict(item) for item in data.get("members", [])]
            self.loans = [Loan.from_dict(item) for item in data.get("loans", [])]

        except (json.JSONDecodeError, OSError, KeyError, TypeError) as error:
            print("Could not load library data:", error)
            self.books, self.members, self.loans = [], [], []

    def save_data(self):
        data = {
            "books": [book.to_dict() for book in self.books],
            "members": [member.to_dict() for member in self.members],
            "loans": [loan.to_dict() for loan in self.loans]
        }

        try:
            with DATA_FILE.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError as error:
            print("Could not save library data:", error)

    def list_books(self):
        if not self.books:
            print("\nNo books are available.")
            return

        print("\n--------------- BOOK LIST ---------------")
        for book in self.books:
            status = "Borrowed" if self.find_active_loan(book.isbn) else "Available"
            print(f"Title : {book.title}")
            print(f"Author: {book.author}")
            print(f"Genre : {book.genre}")
            print(f"ISBN  : {book.isbn}")
            print(f"Status: {status}")
            print("-----------------------------------------")

    def search_books(self, keyword):
        keyword = keyword.strip().lower()
        if not keyword:
            print("Search value cannot be empty.")
            return

        matches = [
            book for book in self.books
            if keyword in book.isbn.lower()
            or keyword in book.title.lower()
        ]

        if not matches:
            print("No matching books found.")
            return

        print("\nMatching books:")
        for book in matches:
            status = "Borrowed" if self.find_active_loan(book.isbn) else "Available"
            print(f"{book.title} | {book.author} | {book.genre} | "
                  f"ISBN: {book.isbn} | {status}")

    def find_active_loan(self, isbn):
        for loan in self.loans:
            if loan.book_isbn == isbn:
                return loan
        return None

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def find_member(self, email):
        for member in self.members:
            if member.email == email.lower():
                return member
        return None

    def borrow_book(self, isbn, member_name, member_email, due_date):
        isbn = isbn.strip()
        member_name = member_name.strip()
        member_email = member_email.strip().lower()

        book = self.find_book(isbn)
        if book is None:
            print("Book not found. Check the ISBN.")
            return False

        if self.find_active_loan(isbn):
            print("This book is already borrowed.")
            return False

        if not member_name or not member_email or "@" not in member_email:
            print("Enter a valid member name and email.")
            return False

        try:
            parsed_due_date = date.fromisoformat(due_date)
            if parsed_due_date < date.today():
                print("Due date cannot be in the past.")
                return False
        except ValueError:
            print("Enter the due date in YYYY-MM-DD format.")
            return False

        member = self.find_member(member_email)
        if member is None:
            self.members.append(Member(member_name, member_email))

        self.loans.append(Loan(isbn, member_email, due_date))
        self.save_data()
        print(f"Book '{book.title}' borrowed successfully.")
        return True

    def return_book(self, isbn):
        isbn = isbn.strip()
        for loan in self.loans:
            if loan.book_isbn == isbn:
                self.loans.remove(loan)
                self.save_data()
                print("Book returned successfully.")
                return True

        print("No active loan found for this ISBN.")
        return False

    def borrowing_history(self, member_email):
        member_email = member_email.strip().lower()
        member = self.find_member(member_email)

        if member is None:
            print("Member not found.")
            return

        member_loans = [
            loan for loan in self.loans
            if loan.member_email == member_email
        ]

        print(f"\nBorrowing history for {member.name} ({member.email})")
        if not member_loans:
            print("No active borrowed books.")
            return

        for loan in member_loans:
            book = self.find_book(loan.book_isbn)
            title = book.title if book else "Unknown book"
            status = "OVERDUE" if loan.is_overdue() else "Borrowed"
            print(f"{title} | ISBN: {loan.book_isbn} | "
                  f"Due: {loan.due_date} | {status}")

    def show_overdue_books(self):
        overdue = [loan for loan in self.loans if loan.is_overdue()]
        if not overdue:
            print("\nThere are no overdue books.")
            return

        print("\n--------------- OVERDUE BOOKS ---------------")
        for loan in overdue:
            book = self.find_book(loan.book_isbn)
            member = self.find_member(loan.member_email)
            title = book.title if book else "Unknown book"
            name = member.name if member else loan.member_email
            print(f"{title} | Borrower: {name} | Due date: {loan.due_date}")


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def main():
    library = Library()

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. List books")
        print("2. Search books")
        print("3. Borrow book")
        print("4. Return book")
        print("5. View borrowing history")
        print("6. View overdue books")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.list_books()

        elif choice == "2":
            keyword = get_non_empty("Enter book title or ISBN: ")
            library.search_books(keyword)

        elif choice == "3":
            isbn = get_non_empty("Enter book ISBN: ")
            name = get_non_empty("Enter member name: ")
            email = get_non_empty("Enter member email: ")
            due_date = get_non_empty("Enter due date (YYYY-MM-DD): ")
            library.borrow_book(isbn, name, email, due_date)

        elif choice == "4":
            isbn = get_non_empty("Enter book ISBN to return: ")
            library.return_book(isbn)

        elif choice == "5":
            email = get_non_empty("Enter your registered email: ")
            library.borrowing_history(email)

        elif choice == "6":
            library.show_overdue_books()

        elif choice == "7":
            print("Thank you for using Library Management System.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
