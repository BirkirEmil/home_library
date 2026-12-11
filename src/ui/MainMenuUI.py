# UI layer
from ui.Terminal import FancyTerminal
from ui.BookUI2 import BookUI
from ui.BranchUI import BranchUI
#from ui.FinesUI import FinesUI # gives and error when run
from ui.LoanUI import LoanUI # gives and error when run
from ui.MemberUI import MemberUI
from ui.ReservationUI import ReservationUI

# Wrapper
from logic.LogicWrapper import LogicWrapper

class MainMenuUI:
    def __init__(self) -> None:
        self.fancyTerminal = FancyTerminal()
        self.logicWrapper = LogicWrapper()

        self.memberMenu = MemberUI(self._prompt, self.menuMainMenu,
                                    self.fancyTerminal, self.logicWrapper)
        self.bookMenu2 = BookUI(self._prompt, self.menuMainMenu,
                                    self.fancyTerminal, self.logicWrapper)
        self.loanMenu = LoanUI(self._prompt, self.menuMainMenu,
                                    self.fancyTerminal, self.logicWrapper)
        self.reservationMenu = ReservationUI(self._prompt,
                                    self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
        self.branchMenu = BranchUI(self._prompt, self.menuMainMenu,
                                    self.fancyTerminal, self.logicWrapper)
#        self.fineMenu = FinesUI(self._prompt, self.menuMainMenu,
#                                   self.fancyTerminal, self.logicWrapper)

    def _prompt(self, question: str) -> str:
        """Read a stripped response and return 'back' when the user enters 'q'."""
        answer = input(f"{question}").strip()
        if answer.lower() == "q":
            return "back"
        else:
            return answer

    def menuMainMenu(self) -> None:
        """Display the main menu and open the selected submenu."""
        while True:
            self.fancyTerminal.resetCrumbs()
            self.fancyTerminal.bannerClear()
            print(
                "Welcome, what do you want to do?\n\n"
                "[1] Member\n"
                "[2] Books \n"
                "[3] Loans \n"
                "[4] Reservations\n"
                "[5] Branches\n"
                "[6] Fines\n"
            )

            choice = self._prompt("Please choose an action [1-6]:\t")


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
