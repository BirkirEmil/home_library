import json

from models.loan import Loan

class LoanData:
    def __init__(self):
        pass

    def readFile(self):
        memberData = "jsonData/members.json"
        with open(memberData, "r", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.load(memberFile)
            return memberDataJSON
    def saveLoan(self, memberID):
        newLoanMember = self.readFile(memberID)
        if newLoanMember == memberID:
            return newLoanMember


    def loadLoans(self):
        loans = self.readFile()
        return loans

        

    def loadLoanMember(self, memberID: int):
        pass

    def loadLoanCopy(self, copyID: int):
        pass

    def saveReturnCopy(self, loan):
        pass