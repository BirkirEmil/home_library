from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID, copyID):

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
    
    def listLoans(self):
        loans = self.dataWrapper.listLoans()
        return loans

#-----------------------------------------------------------------------------------------------------

    # Combined infoLoanMember and listLoanMemberHistory to one
    def listLoanMember(self, memberID):
        member = memberID
        loans = self.dataWrapper.listLoanMember(member)
        return loans

#-----------------------------------------------------------------------------------------------------
    
    # Combined infoLoanCopy and listLoanCopyHistory to one
    def infoLoanCopy(self, copyID):
        loans = self.dataWrapper.infoLoanCopy(copyID)

        for loan in loans:
            self.updateLoanStatus(loan)

        return loans

#-----------------------------------------------------------------------------------------------------
    
    def registerReturnCopy(self, copyID):
        loans = self.dataWrapper.registerReturnCopy(copyID)

        for loan in loans:
            self.updateLoanStatus(loan)

    # Missing

#-----------------------------------------------------------------------------------------------------

    def updateLoanStatus(self, loan):
        if loan.status != "Returned":
            if date.today() > loan.loanDueDate:
                loan.status = "Late"
            else:
                loan.status = "Active"

        return loan
    # is this suposed to be here?

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDLoan(self, memberID):
        member = self.dataWrapper.infoMember(memberID)

        if member is not None:
            return True
        return False
    
    """Asks the dataWrapper whether the ID exists."""

#-----------------------------------------------------------------------------------------------------

    def existsCopyIDLoan(self, copyID):
        copy = self.dataWrapper.infoCopy()

        if copy is not None:
            return True
        return False
    
    """Asks the dataWrapper whether the ID exists."""