import json

from models.loan import Loan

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
        pass

    def loadLoanMember(self):
        pass

    def loadLoanHistoryMember(self):
        pass

    def loadLoanCopy(self):
        pass

    def loadLoanCopyHistory(self):
        pass

    def saveReturnCopy(self):
        pass