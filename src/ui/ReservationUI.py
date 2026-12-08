#from models.reservation import Reservation
from logic.LogicWrapper import LogicWrapper 
from ui.Terminal import FancyTerminal
from models.exceptions import LibraryError, QuitInput
from typing import Callable

class ReservationUI:

    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self._prompt: Callable = _prompt
        self.menuMainMenu: Callable = menuMainMenu
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper
    
    def menuReservation(self) -> None:

        while True:
            self.fancyTerminal.bannerClear()
            print("Reservations:\n\n"
            "[1] Register New Reservation\n"
            "[2] View Reservations for a Book\n"
            "[3] View Reservations for a Member\n"
            "[4] Cancel Reservation\n"
        )
            try:
                choice = self._prompt("Please choose an action [1-4]:\t").strip()
                print()
                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.registerReserve()
                    break        
                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.listBookReserve()
                    break
                elif choice == "3":
                    self.fancyTerminal.bannerClear()
                    self.listMemberReserve()
                    break
                elif choice == "4":
                    self.fancyTerminal.bannerClear()
                    self.cancelReserve()
                    break
                else:
                    print("Invalid input, Please try again")
            except QuitInput:
                self.menuMainMenu()        


    def registerReserve(self):
        """Gets the member's and the book's IDs and registers a reservation"""
        try:
            while True:
                print("Register New Reservation:")

                memberID = self._prompt("Please enter Member ID: ")
                if not memberID.isdigit():
                    self.fancyTerminal.resetAfterError("Wrong input, try again")
                    continue
                bookID = self._prompt("Please enter Book ID: ")
                if not bookID.isdigit():
                    self.fancyTerminal.resetAfterError("Wrong input, try again")
                    continue
                memberID = int(memberID)
                bookID = int(bookID)
                #sending info to logicWrapper
                try:
                    reservation = self.logicWrapper.registerReserve(memberID, bookID)
                    #Getting information on the member and the book to print memberName and bookName
                    member = self.logicWrapper.infoMember(memberID)
                    book = self.logicWrapper.infoBook(bookID)
                    queue = self.logicWrapper.listBookReserve(bookID)
                except LibraryError as error:
                    self.fancyTerminal.resetAfterError(error)
                    continue

                self.fancyTerminal.bannerClear()
                print("Reservation made successfully.") ## the look of this needs to be tested
                print(f"Book: {book.bookName}\n"
                    f"Book ID: {bookID}\n"
                    f"Member: {member.memberName} ({memberID})\n"
                    f"Queue position: {reservation.inQueue}\n")
                print("Reservation queue")
                #showing the reservations for the book in order
                self._printBookQueue(queue)
                input("Press anything to go back: ")
                return
        except QuitInput:
                self.menuReservation()


    def listBookReserve(self):
        """Displays active reservations of a particular book"""
        print("View Reservations For a Book:")
        try:
            bookID = self._prompt("Enter Book ID: ")
            if not bookID.isdigit():
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                self.listBookReserve()
            bookID = int(bookID)
            try:
                book = self.logicWrapper.infoBook(bookID)
                reservations = self.logicWrapper.listBookReserve(bookID)
            except LibraryError as error:
                self.fancyTerminal.resetAfterError(error)
                self.listBookReserve()
            
            if not reservations: 
                print(f"No active reservations for {book.bookName}")
            else:
                print(f"All reservations for {book.bookName}:")
                self._printBookQueue(reservations)
            input("Press anything to go back: ")
            return
        except QuitInput:
                self.menuReservation()


    def listMemberReserve(self):
        """Displays active reservations of a particular member"""
        print("View Reservations for a Member:")
        try:
            memberID = self._prompt("Enter member ID: ")
            if not memberID.isdigit():
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                return
            memberID = int(memberID)
            try:
                self.logicWrapper.infoMember(memberID) #logic ætti að raise ef memberid ekki til
                reservations = self.logicWrapper.listMemberReserve(memberID)
            except LibraryError as error:
                self.fancyTerminal.resetAfterError(error)
                return self.listMemberReserve()
            if not reservations:
                print(f"No active reservations for {memberID}")
            else:
                print(f"Active reservations for member ID {memberID}:")
                self._printMemberReservations(reservations)
        except QuitInput:
                self.menuReservation()


    def cancelReserve(self):
        """Cancels a particular active reservation of a particular member"""
        print("Cancel Reservation:")
        try:
            memberID = self._prompt("Please enter Member ID: ")
            if not memberID.isdigit():
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                return
            memberID = int(memberID)
            #Get a list of a member's reservations
            try:
                reservations = self.logicWrapper.listMemberReserve(memberID)
                if not reservations:
                    print(f"No active reservations for {memberID}")
                    return
                print(f"Current active reservations with member ID {memberID}:")
                self._printMemberReservations(reservations)
                try:
                    bookID = self._prompt("Please enter the book ID of the reservation to cancel: ")
                    if not bookID.isdigit():
                        self.fancyTerminal.resetAfterError("Wrong input, try again")
                        return
                    bookID = int(bookID)
                except QuitInput:
                    self.menuReservation()
                self.logicWrapper.cancelReserve(memberID, bookID)
                book = self.logicWrapper.infoBook(bookID)
            except LibraryError as error:
                self.fancyTerminal.resetAfterError(error)
                return self.cancelReserve()
            print(f"The reservation for {book.bookName} has been cancelled")
        except QuitInput:
                self.menuReservation()


    def _printBookQueue(self, reservations) -> None:
        """Prints the reservation queue for a book"""
        print("NO. | MEMBER ID | MEMBER NAME | RESERVED ON")
        print("─" * 70)
        num = 1
        for reservation in reservations:
            member = self.logicWrapper.infoMember(reservation.memberID)
            print(f"{num} │ {reservation.memberID} │ {member.memberName} │ {reservation.startDate}")
            num += 1
    def _printMemberReservations(self, reservations) -> None:
        print("BOOK ID | TITLE | RESERVED ON | STATUS")
        print("─" * 70)
        for reservation in reservations:
            book = self.logicWrapper.infoBook(reservation.bookID)
            print(f"{book.bookID} │ {book.bookName} │ {reservation.startDate} │ {reservation.status}")