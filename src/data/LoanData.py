from models.loan import Loan
import json

class LoanData:
    def __init__(self):
        pass

    def readFile(self):
        with open("jsonData/loanData.json", "r", newline="", encoding="utf-8") as read_file:
            loanDataJSON = json.load(read_file)

        return loanDataJSON
    
    def saveLoan(self, loan):
        pass

    def loadLoans(self):
        loanList = []
        loans = self.readFile()

    def loadLoanMember(self, memberID: int):
        pass

    def loadLoanCopy(self, copyID: int):
        pass

    def saveReturnCopy(self, loan):
        pass