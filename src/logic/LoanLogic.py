from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper
    def registerLoan(self, copyID, memberID):

        loanDate = date.today()
        loanDueDate = loanDate + timedelta(days=30)

        loan = Loan(
            memberLoaned = memberID,
            copyLoaned = copyID,
            loanDate = loanDate,
            loanDueDate = loanDueDate,
            status = "Active"
        )

        return self.dataWrapper.registerLoan(loan)

#-----------------------------------------------------------------------------------------------------
    
    def listLoans(self):
        loans = self.dataWrapper.listLoans()

        for loan in loans:
            self.updateLoanStatus(loan)

        return loans

#-----------------------------------------------------------------------------------------------------

    # Combined infoLoanMember and listLoanMemberHistory to one
    def listLoanMember(self, memberID):
        loans = self.dataWrapper.listLoanMember(memberID)

        for loan in loans:
            self.updateLoanStatus(loan)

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
        copy = self.dataWrapper.infoCopy(copyID)

        if copy is not None:
            return True
        return False
    
    """Asks the dataWrapper whether the ID exists."""