from models.loan import Loan
from logic.LogicWrapper import LogicWrapper
from ui.Terminal import FancyTerminal
from models.exceptions import NotFoundError, AlreadyExistsError

class LoanUI:
    """Displays the user's loan-related options in the system, such as 
    registering a loan or return of a copy and viewing information related to them"""
    
    def __init__(
        self,
        _prompt: Callable,
        menuMainMenu: Callable,
        fancyTerminal: FancyTerminal,
        logicWrapper: LogicWrapper,
    ) -> None:
        self._prompt: Callable = _prompt
        self.menuMainMenu: Callable = menuMainMenu
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper

    
    def menuLoan(self) -> None:
        """Show the loan menu and run the selected action."""
        self.fancyTerminal.clearScreen()
        while True:
            self.fancyTerminal.topBanner()
            print("Loans: \n"
                  "[1] Register Loan\n"
                  "[2] List all current loans for a member\n"
                  "[3] List loan hisory for a member\n"
                  "[4] View loan history for a copy\n"
                  "[5] List all loans\n"
                  "[6] Information of Loaned Copy\n"
                  "[7] Return Loan\n"
                  "[8] View all current overdue loans\n"
                  )
            choice: str = self._prompt("Please choose an action [1-8]:")
            if choice == "back":
                self.fancyTerminal.removeCrumb()
                return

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
                self.listLoanHistory()
                break
            elif choice == "4":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listLoanCopyHistory()
                break
            elif choice == "5":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listLoans()
                break
            elif choice == "6":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.infoLoanCopy()
                break
            elif choice == "7":
                self.fancyTerminal.addCrumb("Return")
                self.fancyTerminal.bannerClear()
                self.registerReturnCopy()
                break
            elif choice == "8":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listCurrentOverdues()
            else:
                print("Invalid input, Please try again")       

    def registerLoan(self) -> None:
        """Create a new loan.
        Gets information about the new loan and sends it to the wrapper."""
        self.fancyTerminal.topBanner()

        print("Register New Loan:")
        memberID = self._prompt("Enter Member ID:")
        if memberID == "back":
            self.fancyTerminal.removeCrumb()
            return
        copyID = self._prompt("Enter Copy ID:")
        if copyID == "back":
            self.fancyTerminal.removeCrumb()
            return

        inMotion = True
        while inMotion:
            confirmation = self._prompt("Please confirm registeration (Y/N):")
            if confirmation == "back":
                self.fancyTerminal.removeCrumb()
                return
                
            if confirmation.lower() == "y":
                try:
                    newLoan = self.logicWrapper.registerLoan(memberID, copyID)
                    print(f"CopyID: {newLoan["copyID"]} Loan Date: {newLoan["loanDueDate"]} Due Date: {newLoan["loanDueDate"]}")
                    input("Press 'Enter' to go back")
                    return
                    
                except AlreadyExistsError as error:
                    self.fancyTerminal.resetAfterError(error)
                    input("Press 'Enter' to go back")
                    return
            
            elif confirmation.lower() == "n":
                print("Loan registration cancelled!")
                
                newRegisteration = self._prompt("Do you want to register a new book?(y/n): ")
                if newRegisteration == "back":
                    self.fancyTerminal.removeCrumb()
                    return
                if newRegisteration == "y":
                    return
                else:
                    return

    def listLoanMember(self):
        inMotion = True
        while inMotion:
            member = self._prompt("Please enter member ID: ")
            if member == "back":
                self.fancyTerminal.removeCrumb()
                return
            try:
                getList = self.logicWrapper.listLoanMember(member)
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back")
                return

            print("List of loans for member:")
            print(f"┌{"─"*15}┬{"─"*26}┬{"─"*25}┐")
            print(f"│{"CopyID:":<15}│{"Loan Date:":<26}│{"Due Date:":<25}│")
            print(f"├{"─"*15}┼{"─"*26}┼{"─"*25}┤")
            for info in getList:
                print(f"│{info.copyID:<14} │ {info.loanDate:<24} │ {info.loanDueDate:<24}│")
            print(f"└{"─"*15}┴{"─"*26}┴{"─"*25}┘")
            input("Press 'Enter' to continue")
            return

    def listLoanHistory(self):
        member = self._prompt("Please enter member ID: ")
        if member == "back":
            self.fancyTerminal.removeCrumb()
            return
        getList: list[Loan] = self.logicWrapper.listLoanHistory(member)

        print(f"┌{"─"*15}┬{"─"*26}┬{"─"*25}┐")
        print(f"│{"CopyID:":<15}│{"Loan Date:":<26}│{"Due Date:":<25}│")
        print(f"├{"─"*15}┼{"─"*26}┼{"─"*25}┤")
        for info in getList:
            print(f"│{info.copyID:<14} │ {info.loanDate:<24} │ {info.loanDueDate:<24}│")
        print(f"└{"─"*15}┴{"─"*26}┴{"─"*25}┘")
        input("Press 'Enter' to continue")

    def listLoanCopyHistory(self):
        self.fancyTerminal.topBanner()
        """Returns a list of all  loans for a given copy"""
        copyID = self._prompt("Please enter copyID: ")
        loanList: list[Loan] = self.logicWrapper.listLoanCopyHistory(copyID)

        print(f"┌{"─"*15}┬{"─"*17}┬{"─"*17}┬{"─"*15}┐")
        print(f"│{"CopyID":<15}│{"Loan Date":<17}│{"Due Date":<17}│{"Fine Status":<15}│")
        print(f"├{"─"*15}┼{"─"*17}┼{"─"*17}┼{"─"*15}┤")
        for info in loanList:
            print(f"│{info["copyID"]:<15}│{info["loanDate"]:<17}│{info["loanDueDate"]:<17}│{info["fineStatus"]:<15}│")
        print(f"└{"─"*15}┴{"─"*17}┴{"─"*17}┴{"─"*15}┘")
        input("Press Enter to continue")


    def listLoans(self):
        """Returns a list of all registered loans."""
        self.fancyTerminal.topBanner()
        print("View all Current Loans:")
        loanList: list[Loan] = self.logicWrapper.listLoans()

        print(f"┌{"─"*15}┬{"─"*17}┬{"─"*17}┬{"─"*15}┐")
        print(f"│{"CopyID":<15}│{"Loan Date":<17}│{"Due Date":<17}│{"Fine Status":<15}│")
        print(f"├{"─"*15}┼{"─"*17}┼{"─"*17}┼{"─"*15}┤")
        for info in loanList:
            print(f"│{info.copyID:<15}│{info.loanDate:<17}│{info.loanDueDate:<17}│{info.status:<15}│")
        print(f"└{"─"*15}┴{"─"*17}┴{"─"*17}┴{"─"*15}┘")
        
        input("Press Enter to continue")

    def infoLoanCopy(self):
        """Returns all loan information of a book copy."""
        self.fancyTerminal.topBanner()
        print("Information of Loaned Copy:")
        
        copyID = self._prompt("Please enter Copy ID:")
        if copyID == "back":
            self.fancyTerminal.removeCrumb()
            return

        copy = self.logicWrapper.infoLoanCopy(copyID)

        if not copy:
            print(f"{copyID} is available!")

        else:
            print(
                f"Copy ID: {copy.copyID}, Loan date: {copy.loanDate}, Due date: {copy.loanDueDate}, fineStatus: {copy.status}")
        input("Press Enter to continue")

    def registerReturnCopy(self) -> None:
        """Allows to returns of a book copy by entering a valid physical book copy ID."""
        self.fancyTerminal.topBanner()
        print("Register Return:")

        copyID = self._prompt("Please enter Copy ID:")
        if copyID == "back":
            self.fancyTerminal.removeCrumb()
            return

        self.logicWrapper.registerReturnCopy(copyID)

        print(f"Copy: {copyID} succesfully returned")
        input("Press Enter to continue")

    def listCurrentOverdues(self) -> None:
        """Returns a list of all overdue loans."""
        self.fancyTerminal.topBanner()

        try:        
            getList:list[Loan] = self.logicWrapper.listCurrentOverdues()
            print(f"┌{"─"*15}┬{"─"*17}┬{"─"*17}┬{"─"*15}┐")
            print(f"│{"CopyID":<15}│{"Loan Date":<17}│{"Due Date":<17}│{"Fine Status":<15}│")
            print(f"├{"─"*15}┼{"─"*17}┼{"─"*17}┼{"─"*15}┤")
            for info in getList:
                print(f"│{info["copyID"]:<15}│{info["loanDate"]:<17}│{info["loanDueDate"]:<17}│{info["fineStatus"]:<15}│")
            print(f"└{"─"*15}┴{"─"*17}┴{"─"*17}┴{"─"*15}┘")
            input("Press Enter to continue")

        except NotFoundError as error:
            self.fancyTerminal.resetAfterError(error)
            input("Press 'Enter' to go back")
            return

