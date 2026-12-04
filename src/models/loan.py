from datetime import date
class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a particular physical copy of a book.
    """

    def __init__(
        self,
        memberLoaned: int | None = None, #memberID
        copyLoaned: int | None = None, #copyID
        #pæla að hafa default none á bæði member og copy því það er 
        #hægt að leita að láni út frá öðru hvoru og sleppa þá hinu
        loanDate: date = None,
        loanDueDate: date = None,
        returnDate: date = None
    ) -> None:
        self.memberLoaned = memberLoaned #vantar memberID
        self.copyLoaned = copyLoaned #vantar copyID
        self.loanDate = loanDate
        self.loanDueDate = loanDueDate
        self.returnDate = returnDate

    def __repr__(self):
        return f"Loan info: {self.memberLoaned},{self.copyLoaned},{self.loanDate},{self.loanDueDate},{self.returnDate}"