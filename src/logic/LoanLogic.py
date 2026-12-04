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
        return self.dataWrapper.listLoans()

#-----------------------------------------------------------------------------------------------------

    # Combined infoLoanMember and listLoanMemberHistory to one
    def listLoanMember(self, memberID):
        return self.dataWrapper.listLoanMember(memberID)

#-----------------------------------------------------------------------------------------------------
    
    # Combined infoLoanCopy and listLoanCopyHistory to one
    def infoLoanCopy(self, copyID):
        return self.dataWrapper.infoLoanCopy(copyID)

#-----------------------------------------------------------------------------------------------------
    
    def registerReturnCopy(self, copyID):
        return self.dataWrapper.registerReturnCopy(copyID)

#-----------------------------------------------------------------------------------------------------

    def updateLoanStatus(self, loan):
        if loan.status != "Returned":
            if date.today() > loan.loanDueDate:
                loan.status = "Late"
            else:
                loan.status = "Active"

        return loan