from models.loan import Loan
from logic.LogicWrapper import LogicWrapper
from ui.Terminal import FancyTerminal

class LoanUI:
    def __init__(self, _prompt: None, menuMainMenu:None, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self._prompt = _prompt
        self.menuMainMenu = menuMainMenu
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper



    def menuLoan(self):
        while True:
            self.fancyTerminal.topBanner()
            print("Loans: \n"
                  "[1] Register Loan\n"
                  "[2] List all loans for a member\n"
                  "[3] List all loans\n"
                  "[4] Information of Loaned Copy\n"
                  "[5] Return Loan\n"
                  "[6] View all current overdue loans"
                  )
            choice: str = self._prompt("Please choose an action [1-6]:")

            if choice == "1":
                self.fancyTerminal.addCrumb("Register")
                self.fancyTerminal.bannerClear()
                self.registerLoan()
                break
            elif choice == "2":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listLoanMember()
                break
            elif choice == "3":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listLoans()
                break
            elif choice == "4":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.infoLoanCopy()
                break
            elif choice == "5":
                self.fancyTerminal.addCrumb("Return")
                self.fancyTerminal.bannerClear()
                self.registerReturnCopy()
                break
            elif choice == "6":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listCurrentOverdues()
                break
            else:
                print("Invalid input, Please try again")       

        
    def registerLoan(self):
        self.fancyTerminal.topBanner()

        print("Register New Loan:")
        memberID = int(input("Enter Member ID:"))
        copyID = int(input("Enter Copy ID:"))

        while True:
            confirmation = input("Please confirm registeration (Y/N):")

            if confirmation.lower() == "y":
                newLoan = self.logicWrapper.registerLoan(memberID, copyID)

                if isinstance(newLoan, Loan):
                    print("Loan successfully added!")
                    print(f"Loan date: {newLoan.loanDate} | Due date: {newLoan.loanDueDate}")
                else:
                    print(newLoan)
            

            elif confirmation.lower() == "n":
                print("Loan registration cancelled!")

            newRegisteration = input("Do you want to register a new book?(y/n): ")
            if newRegisteration == "y":
                return self.registerLoan()
            else:
                return self.menuMainMenu()

    def listLoanMember(self):
        self.fancyTerminal.topBanner()
        member = int(input("Please enter member ID: "))
        getList = self.logicWrapper.listLoanMember(member)

        if not getList:
            print("No loans found for member!")
        else:
            print(f"All current loans for member:")

        for info in getList:
            print(f"{info["CopyID"]}, {info["loanDate"]} {info["dueDate"]}")

        input("Literally press anything to continue")

    def listLoans(self):
        self.fancyTerminal.topBanner()
        print("View all Current Loans:")
        loanList: list[Loan] = self.logicWrapper.listLoans()

        for items in loanList:
            print(
                items["CopyID"],
                items["loanDate"],
                items["dueDate"],
                items["fineStatus"]
                )
        input("Literally press anything to continue")

    def infoLoanCopy(self):
        self.fancyTerminal.topBanner()
        print("Information of Loaned Copy:")
        
        copyID = int(input("Please enter Copy ID:"))

        copy = self.logicWrapper.infoLoanCopy(copyID)

        if not copy:
            print(f"{copyID} is available!")

        else:
            print(f"Copy ID: {copy.copyID}, Loan date: {copy.loanDate}, Due date: {copy.loanDueDate}, Fine Status: {copy.status}")
        input("Literally press anything to continue")


    def registerReturnCopy(self):
        self.fancyTerminal.topBanner()
        print("Register Return:")
        copyID = int(input("Please enter Copy ID:"))

        registerReturn = self.logicWrapper.registerReturnCopy(copyID)

        if registerReturn == True:
            print("Copy has been returned!")
        else:
            print("Copy isnt loaned currently")

        input("Literally press anything to continue")


    def listCurrentOverdues(self):
        self.fancyTerminal.topBanner()

        getList:list[Loan] = self.logicWrapper.listCurrentOverdues()

        for item in getList:
            print(item["CopyID"], item["loanDate"], item["dueDate"], item["fineStatus"])
        input("Literally press anything to continue")


