import json
from datetime import datetime,timedelta
from models.loan import Loan

class LoanData:

    cache:list = None

    def __init__(self):
        pass
    
    def bookFile(self):
        bookData = "jsonData/bookData.json"
        with open(bookData, "r", newline="", encoding="utf-8")as bookFile:
            bookDataJSON = json.load(bookFile)
        return bookDataJSON

    def readFile(self):
        if self.cache != None:
            return self.cache
        
        memberData = "jsonData/members.json"
        with open(memberData, "r", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.load(memberFile)
        self.cache = memberDataJSON
        return memberDataJSON
    
    def saveFile(self, data):
        memberData = "jsonData/members.json"

        with open(memberData, "w", newline="", encoding="utf-8")as memberFile:
            json.dump(data, memberFile, indent=4, ensure_ascii=False)
        self.cache = data

    def saveLoan(self, memberID, copyID):
        
        data = self.readFile()
        books = self.bookFile()

        today = datetime.today()
        dueDate = datetime.today() + timedelta(days=30)

        copyFound = False

        for book in books:
            if copyID in book["Copies"]:
                copyFound = True

        if not copyFound:
            return("Copy does not exist")

        for info in data:
            for loan in info["Loans"]:
                if copyID == loan["CopyID"]:
                    return("Copy already on a loan! Sorry!")
                
            if memberID == info["ID"] and copyID != info["Loans"]:
                info["Loans"].append({
                    "CopyID": copyID,
                    "loanDate": today.strftime("%d-%m-%y"),
                    "dueDate": dueDate.strftime("%d-%m-%y"),
                    "fineStatus": "Inactive"
                })
                self.saveFile(data)
                return True
        
            

    def loadLoans(self):
        loans = self.readFile()
        books = self.bookFile()

        returnList = []
        for loanInfo in loans:
            for getLoan in loanInfo["Loans"]:
                for book in books:
                    if getLoan["CopyID"] in book["Copies"]:
                        returnList.append({
                            "Name": loanInfo["Name"],
                            "MemberID": loanInfo["ID"],
                            "Title": book["Title"],
                            "CopyID": getLoan["CopyID"],
                            "loanDate": getLoan["loanDate"],
                            "dueDate": getLoan["dueDate"],
                            "fineStatus": getLoan["fineStatus"]
                        })
        return returnList


    def loadLoanMember(self, memberID):
        loans = self.readFile()
        returnList = []
        for loan in loans:
            if memberID == loan["ID"]:
                for loanInfo in loan["Loans"]:
                    returnList.append({
                        "Name": loan["Name"],
                        "MemberID": loan["ID"],
                        "CopyID": loanInfo["CopyID"],
                        "loanDate": loanInfo["loanDate"],
                        "dueDate": loanInfo["dueDate"],
                        "fineStatus": loanInfo["fineStatus"]
                    })
        return returnList


    def loadLoanCopy(self, copyID: int):
        for info in self.readFile():
            for infoLoan in info["Loans"]:
                if copyID == infoLoan["CopyID"]:
                    loan = Loan(
                        copyID = infoLoan["CopyID"],
                        loanDate = infoLoan["loanDate"],
                        loanDueDate = infoLoan["dueDate"],
                        status = infoLoan["fineStatus"]
                    )
                    return loan

    def saveReturnCopy(self, copyID):
        readFile = self.readFile()
        for info in readFile:
            itemList = []
            for infoLoan in info["Loans"]:
                if copyID == infoLoan["CopyID"]:
                    continue
                else:
                    itemList.append(infoLoan)
            info["Loans"] = itemList

        self.saveFile(readFile)

    def loadCurrentOverdues(self):
        readFile = self.readFile()

        currentOverDues: list[Loan] = []
        for info in readFile:
            for loanInfo in info["Loans"]:
                if loanInfo["fineStatus"] == "Active":
                    currentOverDues.append(loanInfo)
        return currentOverDues

    def editFineStatus(self):
        readFile = self.readFile()

        emptyList = []
        for info in readFile:
            print(info)
            for fineStatus in info["Loans"]:
                print(fineStatus)
                if fineStatus["fineStatus"] == "Inactive":
                    emptyList.append({fineStatus["fineStatus"]})
        return emptyList

    def saveFineStatus(self, fineStatus,copyID):
        readFile = self.readFile()

        for info in readFile:
            for loanInfo in info["Loans"]:
                if copyID == loanInfo["CopyID"]:
                    loanInfo["fineStatus"] = fineStatus
        self.saveFile(readFile)

        
