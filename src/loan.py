from datetime import date


class Loan:
    def __init__(self, book_isbn, member_email, due_date):
        self.book_isbn = book_isbn.strip()
        self.member_email = member_email.strip().lower()
        self.due_date = due_date.strip()

    def to_dict(self):
        return {
            "book_isbn": self.book_isbn,
            "member_email": self.member_email,
            "due_date": self.due_date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["book_isbn"], data["member_email"], data["due_date"])

    def is_overdue(self):
        try:
            return date.fromisoformat(self.due_date) < date.today()
        except ValueError:
            return False
