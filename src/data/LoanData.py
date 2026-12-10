from models.loan import Loan
from data.Helper import Helpers
import json

class LoanData:

    def __init__(self):
        self.helper = Helpers()
        self.fileName = "members.json"

    def readFile(self):
        return self.helper._readFile(self.fileName)

    def saveLoan(self, data):
        oldFiles = self.helper._readFile(self.fileName)

        oldFiles = {
            "MemberID" = data.memberID,
            ""
        }
        self.helper._writeFile(self.fileName,data)

    def loadLoans(self) -> list[Loan]:
        listMember = []
        memberList = self.helper._readFile("members.json")
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = loanInfo["CopyID"],
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["dueDate"],
                    status = loanInfo["fineStatus"]
                )
                listMember.append(loanInfo)
        return listMember

    def loadLoanCopy(self, copyID):
        listMember = []
        memberList = self.readFile("members.json")
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = copyID,
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["dueDate"],
                    status = loanInfo["fineStatus"]
                )
                listMember.append(loanInfo)
        return listMember