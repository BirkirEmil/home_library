from datetime import date

from models.fine import Fine
from data.DataWrapper import DataWrapper

class FineLogic:
    def __init__(self, dataWrapper: DataWrapper)-> None:
        self.dataWrapper = dataWrapper
              
    def listCurrentOverdues(self):
        pass

    def listFinesMember(self, memberID: int) -> list[Fine]:
        """Calls fine and returns a list of fines for a member."""
        getMember = self.dataWrapper.listFinesMember(memberID)

        if not getMember[2]:
            return("Member does not have any outstanding fines")
        else:
            calcFine = self.calcFine(memberID)

            return calcFine
        

    def calcFine(self, memberID: int) -> int:
        """Calculates the fine for a member."""
        FINE_RATE = 100

        getInfo = self.dataWrapper.listFinesMember(memberID)
        loanList = []

        for i in getInfo[2]:
            loanList.append(i)

        totalOwed = 0
        for i in loanList:
            if i["fineStatus"] == "paid":
                continue

            loanDays = self.dayLogic(i["loanDate"], i["loanMonth"], i["loanYear"])

            today = date.today().day
            month = date.today().month
            year = date.today().year

            currentDay = self.dayLogic(today, month, year)
            dayDifference = currentDay - loanDays

            if dayDifference >= 30:
                totalOwed += dayDifference * FINE_RATE
        return totalOwed

    def dayLogic(self, d: int, m: int, y: int) -> int:
        """Date logic"""

        totalDays = 0
        if y % 4 != 0:
            for i in range(1,m):
                if i == 1 or i == 3 or i == 5 or i == 7 or i == 8 or i == 10 or i ==12:
                    totalDays += 31
                elif i == 2:
                    totalDays += 28
                elif i == 4 or i == 6 or i == 9 or i == 11:
                    totalDays += 30
            return totalDays + d

        elif y % 4 == 0 or y % 400 == 0:
            for i in range(1,m):
                if i == 1 or i == 3 or i == 5 or i == 7 or i == 8 or i == 10 or i ==12:
                    totalDays += 31
                elif i == 2:
                    totalDays += 29
                elif i == 4 or i == 6 or i == 9 or i == 11:
                    totalDays += 30
            return totalDays + d
    
    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise