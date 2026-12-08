from ui.Terminal import FancyTerminal
from models.exceptions import LibraryError, QuitInput
from ui.BookUI import BookUI
from ui.BranchUI import BranchUI
#from ui.FinesUI import FinesUI # gives and error when run
#from ui.LoanUI import LoanUI # gives and error when run
from ui.MemberUI import MemberUI
from ui.ReservationUI import ReservationUI

from logic.LogicWrapper import LogicWrapper

class MainMenuUI:
    def __init__(self):
        self.fancyTerminal = FancyTerminal()
        self.fancyTerminal = FancyTerminal()
        self.logicWrapper = LogicWrapper()

        self.memberMenu = MemberUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
        self.bookMenu = BookUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
#        self.loanMenu = LoanUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
        self.reservationMenu = ReservationUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
        self.branchMenu = BranchUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)
#        self.fineMenu = FinesUI(self._prompt, self.menuMainMenu, self.fancyTerminal, self.logicWrapper)

    def _prompt(self, question: any) -> str:
        answer = input(f"{question}").strip()
        if answer.lower() == "q":
            raise QuitInput
        return answer

    def menuMainMenu(self) -> None:
        self.fancyTerminal.bannerClear()
        while True:
            print(
                "Welcome NAME, what do you want to do:\n\n"
                "[1] Member\n"
                "[2] Books \n"
                "[3] Loans \n"
                "[4] Reservations\n"
                "[5] Branches\n"
                "[6] Fines\n"
            )

            choice = input("Please choose an action [1-6]:\t")
            

            if choice == "1":
                self.memberMenu.menuMember()
                break

            elif choice == "2":
                self.bookMenu.menuBook()
                break

            elif choice == "3":
                self.loanMenu.menuLoan()
                break

            elif choice == "4":
                self.reservationMenu.menuReservation()
                break

            elif choice == "5":
                self.branchMenu.menuBranch()
                break

            elif choice == "6":
                self.fineMenu.memberFines()
                break
            
            elif choice == "q":
                raise SystemExit
                
            
            else:
                self.fancyTerminal.bannerClear()
                print("Invalid input, Please try again \n")