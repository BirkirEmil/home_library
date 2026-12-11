import json

from datetime import date, timedelta
from models.fine import Fine


class FineData:
    def __init__(self) -> None:
        pass

    def bookFile(self) -> list:
        """Reads and returns book data from bookData.json."""
        bookDataFile = "jsonData/bookData.json"
        with open(bookDataFile, "r", newline="", encoding="utf-8") as bookFile:
            bookData = json.load(bookFile)
        return bookData

    def readFile(self) -> list:
        """Reads and returns member data from members.json."""
        memberDataFile = "jsonData/members.json"
        with open(memberDataFile, "r", newline="", encoding="utf-8") as memberFile:
            memberData = json.load(memberFile)
        return memberData

    def saveFile(self, data) -> None:
        """Saves member data to members.json."""
        memberData = "jsonData/members.json"
        with open(memberData, "w", newline="", encoding="utf-8") as f:
            return json.dump(data)

    def loadCurrentOverdues(self):
        """Returns a list of unpaid fine statuses, or a message if none are found."""
        memberInfo = self.readFile()

        overDueLoans = []
        for info in memberInfo:
            if info["Loans"]["fineStatus"] == "unpaid":
                overDueLoans.append(info["Loans"]["fineStatus"])
            else:
                continue

        if not overDueLoans:
            return "No overdue loans found!"
        else:
            return overDueLoans

    def loadFinesMember(self, memberID: int) -> list[object]:
        """Returns the member's ID, name, loans and any matching book details."""
        memberInfo = self.readFile()

        for info in memberInfo:
            if memberID == info["ID"]:
                id = info["ID"]
                name = info["Name"]
                loans = info["Loans"]
                returnMemberData = [id, name, loans]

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
