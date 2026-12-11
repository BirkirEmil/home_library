from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID: int, copyID: int) -> Loan | str | None:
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
#-----------------------------------------------------------------------------------------------------
    
    def listLoans(self)  -> list[Loan]:
        """Returns a list of all current loans."""
        loans = self.dataWrapper.listLoans()
        return loans

#-----------------------------------------------------------------------------------------------------

    def listLoanMember(self, memberID: int) -> list[Loan]:
        """Returns the loans for the given member."""
        loans = self.dataWrapper.listLoanMember(memberID)
        return loans

#-----------------------------------------------------------------------------------------------------
    
    # Combined infoLoanCopy and listLoanCopyHistory to one
    def infoLoanCopy(self, copyID: int) -> Loan | None:
        """Returns the loan history for the given copy."""
        return self.dataWrapper.infoLoanCopy(copyID)


#-----------------------------------------------------------------------------------------------------
    
    def registerReturnCopy(self, copyID: int) -> str:
        """Record the copy's return and report whether it was on loan. """
        data = self.dataWrapper.registerReturnCopy(copyID)

        if data == True:
            return "Copy return success!"
        else:
            return "Copy not loaned!"
        

#-----------------------------------------------------------------------------------------------------

    def updateLoanStatus(self, loan: Loan) -> Loan:
        """Update the loan status based on its due date and return the loan.

        Returned loans keep their status. Other loans are Late after the
        due date and Active through the due date.
        """
        if loan.status != "Returned":
            if date.today() > loan.loanDueDate:
                loan.status = "Late"
            else:
                loan.status = "Active"

        return loan
    # is this suposed to be here?

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDLoan(self, memberID: int) -> bool:
        """Returns wether a member with the given ID exists.
        Asks the dataWrapper whether the ID exists."""
        member = self.dataWrapper.infoMember(memberID)

        if member is not None:
            return True
        return False
    
    

#-----------------------------------------------------------------------------------------------------

    def existsCopyIDLoan(self, copyID: int) -> bool:
        """Asks the dataWrapper whether the ID exists."""
        copy = self.dataWrapper.infoCopy()

        if copy is not None:
            return True
        return False
    
    