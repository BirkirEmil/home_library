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
    
    def saveFile(self):
        memberData = "jsonData/members.json"
        with open(memberData, "w", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.dump(memberFile)
        return memberDataJSON

    def saveLoan(self):
        data = self.readFile()
        updateList = []

        for i in data:
            print(i)

    def loadLoans(self):
        loanList = []
        loans = self.readFile()
        for loan in loans:
            print(loan)

    def loadLoanMember(self, memberID):
        loans = self.readFile()
        for loan in loans:
            print(loan)
            if memberID == loan["ID"]:
                return loan

    def loadLoanCopy(self, copyID: int):
        pass

    def saveReturnCopy(self, loan):
        pass