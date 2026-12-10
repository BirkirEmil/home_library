#from models.reservation import Reservation
from logic.LogicWrapper import LogicWrapper 
from ui.Terminal import FancyTerminal
from models.exceptions import LibraryError, QuitInput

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
        """Gets the member's and the book's IDs and registers a reservation."""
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
                print("Reservation successfully made!\n") ## the look of this needs to be tested
                print(
                    f"┌{"─"*20}┬{"─"*47}┐\n"
                    f"│ {"Book ID:": <19}│ {bookID: <46}│\n"
                    f"│ {"Member:": <19}│ {f'{member.memberName} ({memberID})': <46}│\n"
                    f"│ {"Queue position:": <19}│ {reservation.inQueue: <46}│\n"
                    f"└{"─"*20}┴{"─"*47}┘\n"
                    )
                print("Reservation queue\n")
                #showing the reservations for the book in order
                self._printBookQueue(queue)
                input("Press anything to go back: ")
                self.menuReservation()
        except QuitInput:
                self.menuReservation()


    def listBookReserve(self):
        """Displays active reservations of a particular book."""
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
                self.fancyTerminal.bannerClear()
                print(f"All reservations for {book.bookName}:\n")
                self._printBookQueue(reservations)
                input("Press anything to go back: ")
                self.menuReservation()
        except QuitInput:
                self.menuReservation()


    def listMemberReserve(self):
        """Displays active reservations of a particular member."""
        print("View Reservations for a Member:")
        try:
            memberID = self._prompt("Enter member ID: ")
        except QuitInput:
                self.menuReservation()
        if not memberID.isdigit():
            self.fancyTerminal.resetAfterError("Wrong input, try again")
            self.listMemberReserve()
        memberID = int(memberID)
        try:
            self.logicWrapper.infoMember(memberID) #logic ætti að raise ef memberid ekki til
            reservations = self.logicWrapper.listMemberReserve(memberID)
        except LibraryError as error:
            self.fancyTerminal.resetAfterError(error)
            self.listMemberReserve()
        if not reservations:
            print(f"No active reservations for {memberID}")
        else:
            self.fancyTerminal.bannerClear()
            print(f"Active reservations for member ID {memberID}:\n")
            self._printMemberReservations(reservations)
            input("Press anything to go back: ")
            self.menuReservation()
        


    def cancelReserve(self):
        """Cancels a particular active reservation of a particular member."""
        print("Cancel Reservation:")
        try:
            memberID = self._prompt("Please enter Member ID: ")
        except QuitInput:
                self.menuReservation()
        if not memberID.isdigit():
            self.fancyTerminal.resetAfterError("Wrong input, try again")
            self.cancelReserve()
        memberID = int(memberID)
        #Get a list of a member's reservations
        try:
            reservations = self.logicWrapper.listMemberReserve(memberID)
            if not reservations:
                print(f"No active reservations for {memberID}")
                self.cancelReserve()
            print(f"Current active reservations with member ID {memberID}:")
            self._printMemberReservations(reservations)
            try:
                bookID = self._prompt("Please enter the book ID of the reservation to cancel: ")
            except:
                self.menuReservation()
            if not bookID.isdigit():
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                self.cancelReserve()
            bookID = int(bookID)
            self.logicWrapper.cancelReserve(memberID, bookID)
            book = self.logicWrapper.infoBook(bookID)
        except LibraryError as error:
            self.fancyTerminal.resetAfterError(error)
            self.cancelReserve()
        print(f"The reservation for {book.bookName} has been cancelled")
    


    def _printBookQueue(self, reservations) -> None:
        """Prints the reservation queue for a book."""
        print(f"┌{"─"*11}┬{"─"*11}┬{"─"*26}┬{"─"*17}┐")
        print(f"│ {"NO.": <10}│ {"MEMBER ID": <10}│ {"MEMBER NAME": <25}│ {"RESERVED ON": <16}│")
        print(f"├{"─"*11}┼{"─"*11}┼{"─"*26}┼{"─"*17}┤")
        num = 1
        for reservation in reservations:
            member = self.logicWrapper.infoMember(reservation.memberID)
            print(f"│ {num:<10}│ {reservation.memberID:<10}│ {member.memberName:<25}│ {reservation.startDate!s: <16}│")
            num += 1
        print(f"└{"─"*11}┴{"─"*11}┴{"─"*26}┴{"─"*17}┘")
        print()
        
        
    def _printMemberReservations(self, reservations) -> None:
        """Returns a list of  members with reservations. Displays the book ID, book title, the date they reserved it and status shows wether it is canceled or active."""
        print(f"┌{"─"*9}┬{"─"*25}┬{"─"*21}┬{"─"*11}┐")
        print(f"│ {"BOOK ID": <8}│ {"TITLE": <24}│ {"RESERVED ON": <20}│ {"STATUS": <10}│")
        print(f"├{"─"*9}┼{"─"*25}┼{"─"*21}┼{"─"*11}┤")
        for reservation in reservations:
            book = self.logicWrapper.infoBook(reservation.bookID)
            print(f"│ {book.bookID:<8}│ {book.bookName:<24}│ {reservation.startDate!s:<20}│ {reservation.status: <10}│")
        print(f"└{"─"*9}┴{"─"*25}┴{"─"*21}┴{"─"*11}┘")
        print()