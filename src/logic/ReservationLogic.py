from models.reservation import Reservation
from data.DataWrapper import DataWrapper
from datetime import date, timedelta
from models.exceptions import NotFoundError, MemberAlreadyInQueue
from logic.BookLogic2 import BookLogic

class ReservationLogic:
    def __init__(self, dataWrapper : DataWrapper, bookLogic2 : BookLogic) -> None:
        self.dataWrapper = dataWrapper
        self.bookLogic2 = bookLogic2

    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        """Registers a member's new reservation for book."""
        if self.dataWrapper.infoMember(memberID) is None:
            raise NotFoundError(f"No member with ID {memberID}")
        if self.bookLogic2.infoBook(bookID) is None:
            raise NotFoundError(f"No book with ID {bookID}")

        queue = self.dataWrapper.listBookReserve(bookID)
        for res in queue:
            if res.memberID == memberID:
                raise MemberAlreadyInQueue()

        reservation = Reservation(
            memberID= memberID,
            bookID= bookID,
            startDate= date.today(),
            inQueue= len(queue) + 1
        )
        self.dataWrapper.registerReserve(reservation)
        return reservation

    def listBookReserve(self, bookID: int) -> list[Reservation]:
        """Lists active reservations for a book, oldest first"""
        self.bookLogic.infoBook(bookID)
        resi = self.dataWrapper.listBookReserve()
        resultList = []
        for res in resi:
            if res["bookID"] == bookID and res["status"] == Reservation.ACTIVE:
                if res.expirationDate == None:
                    resultList.append(res)
                elif date.today() < res.expirationDate:
                    resultList.append(res)
        return resultList
          
    def listMemberReserve(self, memberID: int) -> list[Reservation]:
        """Lists active reservations for a member."""
        if self.dataWrapper.infoMember(memberID) is None:
            raise NotFoundError(f"No member with ID {memberID}")
        return self.dataWrapper.listMemberReserve(memberID)
    
    def cancelReserve(self, memberID: int, bookID: int) -> Reservation:
        """Cancels a member's active reservation for a book."""
        for reservation in self.listMemberReserve(memberID):
            if reservation.bookID == bookID:
                reservation.status = Reservation.CANCELLED
                self.dataWrapper.cancelReserve(reservation)
                return reservation
        raise NotFoundError("No active reservation found for that member and book")
    
    def notifyCopyAvailable(self, bookID: int) -> Reservation | None:
        """Called when a copy of a book is available, sets expiration date for the first waiting reservation."""
        for reservation in self.dataWrapper.listBookReserve(bookID):
            if reservation.expirationDate is None:
                reservation.expirationDate = date.today() + timedelta(days= reservation.RESERVATION_PERIOD)
                self.dataWrapper.cancelReserve(reservation)
                return reservation
    