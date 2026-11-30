from datetime import date
class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a particular physical copy of a book.
    """

    def __init__(
        self,
        memberID: str,
        copyID: str,
        borrowDate: date | None = None,
        dueDate: date | None = None,
        loanID: str | None = None,
        returnDate: date | None = None,

    ) -> None:

        self.memberID = memberID
        self.copyID = copyID
        self.borrowDate = borrowDate
        self.dueDate = dueDate
        self.loanID = loanID
        self.returnDate = returnDate


