# UI layer
from ui.Terminal import FancyTerminal
from ui.BookUI2 import BookUI
from ui.BranchUI import BranchUI
from ui.LoanUI import LoanUI
from ui.MemberUI import MemberUI
from ui.ReservationUI import ReservationUI
# Wrapper
from logic.LogicWrapper import LogicWrapper

class MainMenuUI:
    """The main menu of the program.
    Displays the programs main menu, gives access to all it's sub-operations.
    """

    def __init__(self) -> None:
        self.terminal = FancyTerminal()
        self.logic_wrapper = LogicWrapper()

        self.book_menu = BookUI(self._prompt, self.menu_main_menu,
                                self.terminal, self.logic_wrapper
                                )
        self.member_menu = MemberUI(self._prompt, self.menu_main_menu,
                                    self.terminal, self.logic_wrapper
                                    )
        self.loan_menu = LoanUI(self._prompt, self.menu_main_menu,
                                self.terminal, self.logic_wrapper
                                )

    def _prompt(self, question: str) -> str:
        """Check if user wants to go back.

        Args:
            question: the programs message to display when asking for an input.

        Returns:
            Either "back" when input was 'q' or else the users stripped input.
        """
        answer = input(question).strip()
        if answer.lower() == "q":
            return "back"
        return answer

    def menuMainMenu(self) -> None:
        """Display the main menu and open the selected submenu."""
        while True:
            self.fancyTerminal.resetCrumbs()
            self.fancyTerminal.bannerClear()
            print(
                "Welcome, what do you want to open?\n\n"
                "[1] Books\n"
                "[2] Members \n"
                "[3] Loans \n"
            )

            choice = self._prompt("Please choose [1-3]: ")


            if choice == "1":
                self.fancyTerminal.addCrumb("Members")
                self.memberMenu.menuMember()

            elif choice == "2":
                self.fancyTerminal.addCrumb("Books")
                self.bookMenu2.menuBook()

            elif choice == "3":
                self.fancyTerminal.addCrumb("Loans")
                self.loanMenu.menuLoan()

            elif choice == "4":
                self.fancyTerminal.addCrumb("Reservations")
                self.reservationMenu.menuReservation()

            elif choice == "5":
                self.fancyTerminal.addCrumb("Branches")
                self.branchMenu.menuBranch()

            elif choice == "6":
                self.fancyTerminal.addCrumb("Fines")
                self.fineMenu.memberFines()

            elif choice == "back":
                raise quit()

            else:
                self.fancyTerminal.bannerClear()
                print("Invalid input, Please try again \n")
                input("Press 'Enter' to try again: ")
                self.fancyTerminal.bannerClear()