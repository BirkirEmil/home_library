import json

from datetime import date, timedelta
from models.fine import Fine



class FineData:
    def __init__(self)->None:
        pass

    def bookFile(self):
        bookDataFile = "jsonData/bookData.json"
        with open(bookDataFile, "r", newline="", encoding="utf-8")as bookFile:
            bookData = json.load(bookFile)
        return bookData

    def readFile(self):
        memberDataFile = "jsonData/members.json"
        with open(memberDataFile, "r", newline="", encoding="utf-8")as memberFile:
            memberData = json.load(memberFile)
        return memberData

    def saveFile(self,data):
        memberData = "jsonData/members.json"
        with open(memberData, "w", newline="", encoding="utf-8")as f:
            return json.dump(data)

    def loadCurrentOverdues(self):
        memberInfo = self.readFile()

        overDueLoans = []
        for info in memberInfo:
            if info["Loans"]["fineStatus"] == "unpaid":
                overDueLoans.append(info["Loans"]["fineStatus"])
            else:
                continue

        if not overDueLoans:
            return("No overdue loans found!")
        else:
            return overDueLoans

        

    def loadFinesMember(self,memberID):
        memberInfo = self.readFile()
        
        for info in memberInfo:
            if memberID == info["ID"]:
                id = info["ID"]
                name = info["Name"]
                loans = info["Loans"]
                returnMemberData = [id,name,loans]

        bookInfo = self.bookFile()
        
        for book in bookInfo:
            if book["ID"] in returnMemberData:
                returnMemberData.append([book["Title"], book["ID"]])
        
        return returnMemberData


    def updateFine(self):
        pass

    def saveFine(self):
        pass

    def loadPaidFines(self):
        pass