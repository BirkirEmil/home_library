from models.reservation import Reservation
from logic.LogicWrapper import LogicWrapper 

class ReservationUI:

    def __init__(self, logicWrapper: LogicWrapper):
        self.logicWrapper = logicWrapper
    
    def menuReservation(self):

        while True:
            print("Reservations:\n"
            "[1] Register New Reservation\n"
            "[2] View Reservations for a Book\n"
            "[3] View Reservations for a Member\n"
            "[4] Cancel Reservation\n"
        )

            choice = input("Please choose an action [1-4]:\t").strip()
            print()


            if choice == "1":
                #RegisterNewReservation
                self.registerReserve()
                break
                
            elif choice == "2":
                #ViewReservationsForaBook
                self.listBookReserve()
                break
                
            elif choice == "3":
                #ViewReservationsforaMember
                self.listMemberReserve()
                break
                
            elif choice == "4":
                #CancelReservation
                self.cancelReserve()
                break
                
            else:
                print("Invalid input, Please try again")        

        
    def registerReserve(self):
        """Creates a member's reservation for a specific book. 
        Gets the member's and the book's IDs and sends to the LogicWrapper"""
        print("Register New Reservation:")

        memberID = input("Please enter Member ID: ").strip()
        bookID = input("Please enter Book ID that the member wants to reserve: ").strip()

        #sending info to logicWrapper
        reservation = self.logicWrapper.registerReserve(Reservation(memberID, bookID))
        #Getting information on the member and the book to print memberName and bookName
        member = self.logicWrapper.infoMember(memberID)
        book = self.logicWrapper.infoBook(bookID)

        print("Reservation made successfully.") #vantar eitthvað ef unsuccessful
        print(f"Book: {book.bookName}\nBook ID: {bookID}\n"
              f"Member: {member.memberName} ({memberID})\nQueue position: {reservation.reservationQueue}")
        print()
        print("Reservation queue")
        #showing the reservations for the book in order
        print("NO. | MEMBER ID | MEMBER NAME\t| RESERVED ON")
        reservations = self.logicWrapper.listBookReserve(bookID)
        no = 1
        for reservation in reservations: #fyrir hvert reservation í listanum af reservationsForBook
            member = self.logicWrapper.infoMember(reservation.reservationMember)
            print(f"{no}    | {reservation.reservationMember} | {member.memberName} | {reservation.reservationDate} ")
            no += 1


    def listBookReserve(self):
        """Displays active reservations of a particular book"""
        print("View Reservations For a Book:")
        bookID = input("Enter Book ID: ").strip()
        book = self.logicWrapper.infoBook(bookID)
        
        reservations = self.logicWrapper.listBookReserve(bookID)

        if reservations == None: 
            print(f"No active reservations for {book.bookName}")
        else:
            print(f"All reservations for {book.bookName}:")
            print("NO. | MEMBER ID | MEMBER NAME\t| RESERVED ON")
            no = 1
            for reservation in reservations: #fyrir hvert reservation í listanum af reservationsForBook
                member = self.logicWrapper.infoMember(reservation.reservationMember)
                print(f"{no}    | {reservation.reservationMember} | {member.memberName} | {reservation.reservationDate} ")
                no += 1
            #vantar örugglega að laga spacing í print
        


    def listMemberReserve(self):
        """Displays active reservations of a particular member"""
        print("View Reservations for a Member:")
        memberID = input("Enter member ID: ").strip()

        #Fá lista af member's reservations
        reservations = self.logicWrapper.listMemberReserve(memberID)

        if reservations == None:
            print(f"No active reservations for {memberID}")
        else:
            print(f"Active reservations for member ID {memberID}:")
            print("BOOK ID | TITLE | RESERVED ON")
            for reservation in reservations:
                book = self.logicWrapper.infoBook(reservation.reservedBook)
                print(f"{reservation.reservedBook} | {book.bookName} | {reservation.reservationDate}")

            #vantar print reservations, fer eftir hvernig gögnin koma til baka

    def cancelReserve(self):
        """Cancels a particular active reservation of a particular member"""
        print("Cancel Reservation:")
        memberID = input("Please enter Member ID: ").strip()

        #Fá lista af member's reservations
        reservations = self.logicWrapper.listMemberReserve(memberID)

        if reservations == None:
            print(f"No active reservations for {memberID}")
        else:
            print(f"Current Active Reservations with member ID {memberID}:")
            print("No.   |   BOOK ID   |   TITLE   |   RESERVED ON   |   STATUS")
            no = 1
            for reservation in reservations:
                book = self.logicWrapper.infoBook(reservation.reservedBook)
                print(f"{no} | {reservation.reservedBook} | {book.bookName} | {reservation.reservationDate} | {reservation.reservationStatus}")
                no += 1

            bookID = input("Please enter the book ID of the reservation to cancel: ").strip() #bookID : int
            self.logicWrapper.cancelReserve(memberID, bookID)
            print(f"The reservation for {book.bookName} has been cancelled")
