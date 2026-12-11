from models.loan import Loan
from data.Helper import Helpers
import json

class LoanData:

    def __init__(self):
        self.helper = Helpers()
        self.fileName = "members.json"

    def readFile(self):
        returnData = self.helper._readFile(self.fileName)
        return returnData
    
    def saveLoan(self, data):
        loan = {
            "memberID" : data.memberID,
            "copyID" : data.copyID,
            "loanDate" : data.loanDate,
            "loanDueDate" : data.loanDueDate,
            "returnDate" : data.returnDate,
            "status" : data.status,
        }
        allLoans = self.helper._readFile("members.json")
        for member in allLoans:
            if loan["memberID"] == member["ID"]:
                member["Loans"].append(loan)
        self.helper._writeFile(self.fileName,allLoans)
        return loan

    def loadLoans(self) -> list[Loan]:
        listMember = []
        memberList = self.helper._readFile("members.json")
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = loanInfo["copyID"],
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["loanDueDate"],
                    status = loanInfo["status"]
                )
                listMember.append(loanInfo)
        return listMember

    def loadLoanCopy(self, copyID):
        listMember = []
        memberList = self.readFile()
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = copyID,
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["loanDueDate"],
                    status = loanInfo["status"]
                )
                listMember.append(loanInfo)
        return listMember

    def returnCopy(self, copyID):
        
        memberList = self.helper._readFile("members.json")
        for member in memberList:
            newLoanList = []
            for loanInfo in member["Loans"]:
                if loanInfo["copyID"] == copyID:
                    continue
                else:
                    newLoanList.append(loanInfo)
                    
            member["Loans"] = newLoanList
                    
        self.helper._writeFile(self.fileName,memberList)
        return memberList