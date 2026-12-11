from datetime import date
class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a particular physical copy of a book.
    """

    def __init__(
            self,
            memberID: int | None = None,
            copyID: int | None = None,
            loanDate: date = None,
            loanDueDate: date = None,
            returnDate: date = None,
            status: str = "Active"
            ) -> None:
        self.memberID = memberID
        self.copyID = copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate
        self.status = status

    def __repr__(self):
        """Formats the code in a structured way, and returns it"""
        return f"Loan info: {self.memberID},{self.copyID},{self.loanDate},{self.loanDueDate},{self.returnDate}, {self.status}"
