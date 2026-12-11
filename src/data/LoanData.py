from models.loan import Loan
from data.Helper import Helpers
import json

class LoanData:
    """Saves loan information to loan file and retrieves information and returns to logic layer"""

    def __init__(self) -> None:
        self.helper = Helpers()
        self.fileName = "members.json"
    
    def bookFile(self):
        """Reads and returns book data from bookData.json."""
        bookData = "jsonData/bookData.json"
        with open(bookData, "r", newline="", encoding="utf-8")as bookFile:
            bookDataJSON = json.load(bookFile)
        return bookDataJSON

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

    def loadLoanCopyHistory(self, copyID:int):
        listLoans: list[Loan] = self.helper._readFile("loans.json")

        returnListi = []
        for loan in listLoans:
            if loan["copyID"] == copyID:
                returnListi.append(loan)
        return returnListi