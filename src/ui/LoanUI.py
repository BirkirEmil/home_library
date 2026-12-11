from models.loan import Loan
from logic.LogicWrapper import LogicWrapper
from ui.Terminal import FancyTerminal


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
        while True:
            self.fancyTerminal.topBanner()
            print(
                "Loans: \n"
                "[1] Register Loan\n"
                "[2] Member with Loans\n"
                "[3] Information of Loaned Copy\n"
                "[4] Return Loaned Copy"
            )
            choice = input("Please choose an action [1-4]:\t").strip()
            print()

            if choice == "1":
                self.registerLoan()
                break
            elif choice == "2":
                self.listLoanMember()
                break
            elif choice == "3":
                self.infoLoanCopy()
                break
            elif choice == "4":
                self.registerReturnCopy()
                break
            else:
                print("Invalid input, Please try again")

    def registerLoan(self) -> None:
        """Create a new loan.
        Gets information about the new loan and sends it to the wrapper."""
        self.fancyTerminal.topBanner()

        print("Register New Loan:")
        memberID = self.validID("Enter Member ID:")
        copyID = self.validID("Enter Copy ID:")
        print()

        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")
            return

        while True:
            confirmation = input("Please enter (Y/N):")

            if confirmation.lo0wer() == "y":
                newLoan = self.logicWrapper.registerLoan(memberID, copyID)

                if isinstance(newLoan, Loan):
                    print("Loan successfully added!")
                    print(
                        f"Loan date: {newLoan.loanDate} | Due date: {newLoan.loanDueDate}"
                    )
                else:
                    print(newLoan)
                return

            elif confirmation.lower() == "n":
                print("Loan registration cancelled!")
                return

    def listLoans(self) -> None:
        """Returns a list of all registered loans."""
        self.fancyTerminal.topBanner()
        print("View all Current Loans:")
        loanList: list[Loan] = self.logicWrapper.listLoans()

        for items in loanList:
            print(
                items["Title"],
                items["CopyID"],
                items["Date"],
                items["Name"],
                items["MemberID"],
            )

    def listLoanMember(self) -> None:
        """Returns a list of all loans for a spesific member."""
        self.fancyTerminal.topBanner()
        member = int(input("Please enter member ID: "))
        getList = self.logicWrapper.listLoanMember(member)

        if not getList:
            print("No loans found for member!")
        else:
            print(f"All current loans for member:")

        for info in getList:
            print(f"{info["CopyID"]}, {info["Date"]}")

    def infoLoanCopy(self) -> None:
        """Returns all loan information of a book copy."""
        self.fancyTerminal.topBanner()
        print("Information of Loaned Copy:")

        copyID = self.validID("Please enter Copy ID:")
        print()

        copy = self.logicWrapper.infoLoanCopy(copyID)

        if not copy:
            print(f"{copy.copyID} is available!")

        else:
            print(
                f"Copy ID: {copy.copyID}, Loan date: {copy.loanDate}, Due date: {copy.loanDueDate}, fineStatus: {copy.status}"
            )

    def registerReturnCopy(self) -> None:
        """Allows to returns of a book copy by entering a valid physical book copy ID."""
        self.fancyTerminal.topBanner()
        print("Register Return:")
        copyID = self.validID("Please enter Copy ID:")
        print()

        registerReturn = self.logicWrapper.registerReturnCopy(copyID)

        print(registerReturn)

    def listCurrentOverdues(self) -> None:
        """Returns a list of all overdue loans."""
        self.fancyTerminal.topBanner()

        getList = self.logicWrapper.listCurrentOverdues()

        print(getList)
