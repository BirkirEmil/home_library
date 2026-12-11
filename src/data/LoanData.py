from models.loan import Loan
from data.Helper import Helpers
import json

class LoanData:

    def __init__(self) -> None:
        pass
    
    def bookFile(self):
        """Reads and returns book data from bookData.json."""
        bookData = "jsonData/bookData.json"
        with open(bookData, "r", newline="", encoding="utf-8")as bookFile:
            bookDataJSON = json.load(bookFile)
        return bookDataJSON

    def readFile(self):
        """Returns member data if it was already loaded, otherwise reads it from members.json."""
        if self.loanCache != None:
            return self.loanCache
        
        memberData = "jsonData/members.json"
        with open(memberData, "r", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.load(memberFile)
        self.cache = memberDataJSON
        return memberDataJSON
    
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