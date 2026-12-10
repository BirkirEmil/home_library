from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, datetime, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID, copyID):

        loanDate = date.today()
        loanDueDate = loanDate + timedelta(days=30)

        loan = Loan(
            memberID = memberID,
            copyID = copyID,
            loanDate = loanDate,
            loanDueDate = loanDueDate,
            status = "Active"
        )

        getLoanData = self.dataWrapper.getLoanData()
        getBookData = self.dataWrapper.getBookData()

        copyFound = False

        for copy in getBookData:
            if copyID in copy["Copies"]:
                    copyFound = True

        if not copyFound:
            return("Copy does not exist")

        for info in getLoanData:
            for loanInfo in info["Loans"]:
                if loanInfo["CopyID"] == copyID:
                    return "Copy already on a loan! Sorry!"

        for info in getLoanData:
            if memberID == info["ID"]:
                info["Loans"].append({
                    "CopyID": copyID,
                    "loanDate": loanDate.strftime("%d-%m-%y"),
                    "dueDate": loanDueDate.strftime("%d-%m-%y"),
                    "fineStatus": "Inactive"
                })
                self.dataWrapper.saveLoan(getLoanData)
                return loan

    def listLoans(self):
        loanData = self.dataWrapper.getLoanData()

        returnList = []

        for data in loanData:
            for loan in data["Loans"]:
                returnList.append(loan)
        return returnList

    def listLoanMember(self, memberID):
            loanData = self.dataWrapper.getLoanData()

            returnList = []
            for loan in loanData:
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

    def infoLoanCopy(self, copyID):
        getloanData = self.dataWrapper.getLoanData()

        for info in getloanData:
            for infoLoan in info["Loans"]:
                if copyID == infoLoan["CopyID"]:
                    loan = Loan(
                        copyID = infoLoan["CopyID"],
                        loanDate = infoLoan["loanDate"],
                        loanDueDate = infoLoan["dueDate"],
                        status = infoLoan["fineStatus"]
                    )
                    return loan
        return False


    def registerReturnCopy(self, copyID):
        getLoanData = self.dataWrapper.getLoanData()

        copyFound = False

        for checkCopy in getLoanData:
            for data in checkCopy["Loans"]:
                if copyID == data["CopyID"]:
                    copyFound = True

        if not copyFound:
            return False

        for loanData in getLoanData:
            itemList = []
            for data in loanData["Loans"]:
                if copyID == data["CopyID"]:
                    continue
                else:
                    itemList.append(data)
            loanData["Loans"] = itemList
        self.dataWrapper.saveLoan(getLoanData)
        return True


    def listCurrentOverdues(self):
        getLoanData = self.dataWrapper.getLoanData()

        currentOverDues: list[Loan] = []
        for info in getLoanData:
            for loanInfo in info["Loans"]:
                if loanInfo["fineStatus"] == "Active":
                    currentOverDues.append(loanInfo)
        return currentOverDues
    

    def editFineStatus(self):
        getLoanInfo = self.dataWrapper.listLoans()
        dateToday = date.today()

        for info in getLoanInfo:
            fineStatus = info["fineStatus"]
            loanDueDate = datetime.strptime(info["dueDate"], "%d-%m-%y").date()
            if dateToday >= loanDueDate:
                loanDueDate = loanDueDate.strftime("%d-%m-%y")
                fineStatus = "Active"
                copyID = info["CopyID"]
        self.dataWrapper.saveFineStatus(fineStatus,copyID)
            