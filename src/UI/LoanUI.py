from src.models.loan import Loan

class Loan: 
    """
    Represents a borrowed transactions:
    A particular member borrows a
    particular physical copy of a book.
    """

    def __init__(
        self,
        memberID: str,
        copyID: str,
        borrowDate: date, 
        dueDate: date, 
        loanID: str | None = None,
        returnDate: date | None = None,
    ) -> None:
        self.memberID = memberID
        self.copyID = copyID

        self.borrowDate = borrowDate
        self.dueDate = dueDate
        self.loanID = loanID
        self.returnDate = returnDate

class LoanUI:
    
    def registerLoan(self):
        bookTitle = input("Enter book Title: ").strip()
        if not bookTitle:
            print("Please enter a book title.")
            return
        

    def listLoans(self):
        pass

    def listLoanMember(self):
        pass

    def listLoanHistoryMember(self):
        pass

    def infoLoanCopy(self):
        pass

    def listLoanCopyHistory(self):
        pass

    def regReturnCopy(self):
        pass