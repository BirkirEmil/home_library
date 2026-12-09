from datetime import date
class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a particular physical copy of a book.
    """

    def __init__(self,
                memberID: int | None = None,
                copyID: int | None = None,
                #pæla að hafa default none á bæði member og copy því það er 
                #hægt að leita að láni út frá öðru hvoru og sleppa þá hinu
                loanDate: date = None,
                loanDueDate: date = None,
                returnDate: date = None,
                status: str = "Active") -> None:
        self.memberID = memberID
        self.copyID = copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate
        self.status = status

    def __repr__(self):
        return f"Loan info: {self.memberID},{self.copyID},{self.loanDate},{self.loanDueDate},{self.returnDate}, {self.status}"
