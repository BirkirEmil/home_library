from models.reservation import Reservation
#from logic.LogicWrapper import LogicWrapper 
#from ui.Terminal import FancyTerminal
from models.exceptions import LibraryError, QuitInput

class ReservationUI:

    def __init__(self, _promt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._promt: Callable = _promt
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
                choice = input("Please choose an action [1-4]:\t").strip()
                print()
                if choice == "1":
                    #RegisterNewReservation
                    self.fancyTerminal.bannerClear()
                    self.registerReserve()
                    break        
                elif choice == "2":
                    #ViewReservationsForaBook
                    self.fancyTerminal.bannerClear()
                    self.listBookReserve()
                    break
                elif choice == "3":
                    #ViewReservationsforaMember
                    self.fancyTerminal.bannerClear()
                    self.listMemberReserve()
                    break
                elif choice == "4":
                    #CancelReservation
                    self.fancyTerminal.bannerClear()
                    self.cancelReserve()
                    break
                else:
                    print("Invalid input, Please try again")
            except QuitInput:
                self.menuMainMenu()        

    def _askID(self, prompt: str) -> int | None:
        """Asks for an ID, returns it as an int if a number, None if not"""
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("ID must be a number")
            return None

    #function fyrir að prenta lista?

    def registerReserve(self):
        """Gets the member's and the book's IDs and registers a reservation"""
        print("Register New Reservation:")
        memberID = self._askID("Please enter Member ID: ")
        if memberID is None:
            return
        bookID = self._askID("Please enter Book ID: ")
        if bookID is None:
            return
        #sending info to logicWrapper
        try:
            reservation = self.logicWrapper.registerReserve(memberID, bookID)
        #Getting information on the member and the book to print memberName and bookName
            member = self.logicWrapper.infoMember(memberID)
            book = self.logicWrapper.infoBook(bookID)
            queue = self.logicWrapper.listBookReserve(bookID)
        except LibraryError:
            print("LibraryError þarf örugglega string")
            return
        self.fancyTerminal.topBanner()
        print("Reservation made successfully.")
        print(f"Book: {book.bookName}\nBook ID: {bookID}\n"
              f"Member: {member.memberName} ({memberID})\n"
              f"Queue position: {reservation.inQueue}\n")
        print("Reservation queue")
        #showing the reservations for the book in order
        self._printBookQueue(queue)

    def listBookReserve(self):
        """Displays active reservations of a particular book"""
        print("View Reservations For a Book:")
        bookID = self._askID("Enter Book ID: ")
        if bookID is None:
            return
        try:
            book = self.logicWrapper.infoBook(bookID)
            reservations = self.logicWrapper.listBookReserve(bookID)
        except LibraryError:
            print("eitthvað")
            return
        
        if not reservations: 
            print(f"No active reservations for {book.bookName}")
        else:
            print(f"All reservations for {book.bookName}:")
            self._printBookQueue(reservations)

    def listMemberReserve(self):
        """Displays active reservations of a particular member"""
        print("View Reservations for a Member:")
        memberID = self._askID("Enter member ID: ")
        if memberID is None:
            return

        try:
            self.logicWrapper.infoMember(memberID) #logic ætti að raise ef memberid ekki til
            reservations = self.logicWrapper.listMemberReserve(memberID)
        except LibraryError:
            print("eitthvað")
            return
        if not reservations:
            print(f"No active reservations for {memberID}")
        else:
            print(f"Active reservations for member ID {memberID}:")
            self._printMemberReservations(reservations)

         
    def cancelReserve(self):
        """Cancels a particular active reservation of a particular member"""
        print("Cancel Reservation:")
        memberID = self._askID("Please enter Member ID: ")
        if memberID is None:
            return
        #Fá lista af member's reservations
        try:
            reservations = self.logicWrapper.listMemberReserve(memberID)
            if not reservations:
                print(f"No active reservations for {memberID}")
                return
            print(f"Current active reservations with member ID {memberID}:")
            self._printMemberReservations(reservations)

            bookID = self._askID("Please enter the book ID of the reservation to cancel: ")
            if bookID is None:
                return
            self.logicWrapper.cancelReserve(memberID, bookID)
            book = self.logicWrapper.infoBook(bookID)
        except LibraryError:
            print("eitthvað")
            return
        print(f"The reservation for {book.bookName} has been cancelled")

    def _printBookQueue(self, reservations) -> None:
        """Prints the reservation queue for a book"""
        print("NO. | MEMBER ID | MEMBER NAME | RESERVED ON")
        print("-" * 54)
        num = 1
        for reservation in reservations:
            member = self.logicWrapper.infoMember(reservation.memberID)
            print(f"{num} | {reservation.memberID} | {member.memberName} | {reservation.startDate}")
            num += 1
    def _printMemberReservations(self, reservations) -> None:
        print("BOOK ID | TITLE | RESERVED ON | STATUS")
        print("-" * 54)
        num = 1
        for reservation in reservations:
            book = self.logicWrapper.infoBook(reservation.bookID)
            print(f"{book.bookID} | {book.bookName} | {reservation.startDate} | {reservation.status}")
            num += 1