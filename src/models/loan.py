from datetime import date
class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a particular physical copy of a book.
    """

    def __init__(
        self,
        memberLoaned: str,
        copyLoaned: str,
        loanDate: str,
        loanDueDate: str,
        returnDate: int
        ) -> None:
        self.memberLoaned = memberLoaned #vantar memberID
        self.copyLoaned = copyLoaned #vantar copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate
