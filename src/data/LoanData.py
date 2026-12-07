import json

from models.loan import Loan
import json

class LoanData:
    def __init__(self):
        pass

    def readFile(self, memberID):
        memberData = "jsonData/memberData.json"
        with open(memberData, "r", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.load(memberFile)
    def saveLoan(self, memberID):
        newLoanMember = self.readFile(memberID)
        if newLoanMember == memberID:
            return newLoanMember


    def loadLoans(self):
        loanList = []
        loans = self.readFile()

    def loadLoanMember(self, memberID: int):
        pass

    def loadLoanCopy(self, copyID: int):
        pass

    def saveReturnCopy(self, loan):
        pass