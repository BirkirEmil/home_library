from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID: str, copyID: str) -> Loan | str | None:
        """Register a 30 day loan for the given member and copy of book. 
        Return the loan on success. Otherwhise, return the data wrappers result. """

        loanDate = date.today()
        loanDueDate = loanDate + timedelta(days=30)

        loan = Loan(
            memberID = memberID,
            copyID = copyID,
            loanDate = loanDate,
            loanDueDate = loanDueDate,
            status = "Active"
        )

        result = self.dataWrapper.registerLoan(memberID, copyID)

        if result is True:
            return loan
        return result
    
    def listLoans(self)  -> list[Loan]:
        """Returns a list of all current loans."""
        loans = self.dataWrapper.listLoans()
        return loans

    def listLoanMember(self, memberID: str) -> list[Loan]:
        """Returns the loans for the given member."""
        loans = self.dataWrapper.listLoanMember(memberID)
        return loans

    def infoLoanCopy(self, copyID: str) -> Loan | None:
        """Returns the loan history for the given copy."""
        return self.dataWrapper.infoLoanCopy(copyID)
    
    def registerReturnCopy(self, copyID: int) -> str:
        """Record the copy's return and report whether it was on loan. """
        data = self.dataWrapper.registerReturnCopy(copyID)

        if data == True:
            return "Copy return success!"
        else:
            return "Copy not loaned!"


    def listCurrentOverdues(self):
        data = self.dataWrapper.listCurrentOverdues()
        print(data)

        today = date.today().strftime("%d-%m-%y")
        for i in data:
            print(i)

        return data

    def editFineStatus(self):
        getLoanInfo = self.dataWrapper.listLoans()
        dateToday = date.today().strftime("%d-%m-%y")

        for info in getLoanInfo:
            fineStatus = info["fineStatus"]
            loanDueDate = info["dueDate"]
            print(dateToday, loanDueDate)
            if dateToday >= loanDueDate:
                fineStatus = "Active"

            print(loanDueDate, fineStatus)