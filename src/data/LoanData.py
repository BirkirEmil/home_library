from models.loan import Loan
from data.Helper import Helpers
import json

class LoanData:

    def __init__(self):
        self.helper = Helpers()
        self.fileName = "members.json"

    def readFile(self):
        return self.helper._readFile(self.fileName)
    
    def saveLoan(self, loan: Loan):
        loan = {
            "memberID" : loan.memberID,
            "copyID" : loan.copyID,
            "loanDate" : loan.loanDate,
            "loanDueDate" : loan.loanDueDate,
            "returnDate" : loan.returnDate,
            "fineStatus" : loan.status,
        }

        savedLoans = self.helper._readFile("loans.json")
        for read_loan in savedLoans:
            print(read_loan)
        savedLoans.append(loan)
        self.helper._writeFile("loans.json", savedLoans)

        allMembers = self.helper._readFile("members.json")
        for member in allMembers:
            if loan["memberID"] == member["ID"]:
                member["Loans"].append(loan)
        self.helper._writeFile(self.fileName,allMembers)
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
                    status = loanInfo["fineStatus"]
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
                    status = loanInfo["fineStatus"]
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