from src.models.loan import Loan

class LoanUI:
    
    def regLoan(self):
        memberID = input("Enter member ID: ").strip()
        if not memberID:
            print("Please enter a member ID")
            return
        
        copyID = input("Enter copy ID: ").strip()
        if not copyID:
            print("Please enter a copy ID.")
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