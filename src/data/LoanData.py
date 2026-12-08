import json
from datetime import datetime,timedelta
from models.loan import Loan

class LoanData:
    def __init__(self):
        pass

    def bookFile(self):
        bookData = "jsonData/bookData.json"
        with open(bookData, "r", newline="", encoding="utf-8")as bookFile:
            bookDataJSON = json.load(bookFile)
        return bookDataJSON

    def readFile(self):
        memberData = "jsonData/members.json"
        with open(memberData, "r", newline="", encoding="utf-8")as memberFile:
            memberDataJSON = json.load(memberFile)
        return memberDataJSON
    
    def saveFile(self, data):
        memberData = "jsonData/members.json"

        with open(memberData, "w", newline="", encoding="utf-8")as memberFile:
            json.dump(data, memberFile, indent=4, ensure_ascii=False)

    def saveLoan(self, memberID, copyID):
        data = self.readFile()
        books = self.bookFile()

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
                    "Date": dueDate.strftime("%d-%m-%y"),
                    "fineStatus": None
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
                            "Date": getLoan["Date"],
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
                        "Date": loanInfo["Date"],
                        "fineStatus": loanInfo["fineStatus"]
                    })
        return returnList


    def loadLoanCopy(self, copyID: int):
        pass

    def saveReturnCopy(self, loan):
        pass