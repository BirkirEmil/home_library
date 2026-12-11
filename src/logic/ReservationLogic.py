from models.reservation import Reservation
from data.DataWrapper import DataWrapper
from datetime import date, timedelta
from models.exceptions import NotFoundError, MemberAlreadyInQueue
from logic.BookLogic2 import BookLogic
from logic.MemberLogic import MemberLogic


class ReservationLogic:
    """Sorts and edits reservation data and sends to the data layer for saving and the UI layer to display"""

    def __init__(self, dataWrapper : DataWrapper, bookLogic2 : BookLogic, memberLogic : MemberLogic) -> None:
        self.dataWrapper = dataWrapper
        self.bookLogic2 = bookLogic2
        self.memberLogic = memberLogic

    def registerReserve(self, memberID: str, bookID: str) -> Reservation:
        """Registers a member's new reservation for book."""
        self.memberLogic.infoMember(memberID)
        self.bookLogic2.infoBook(bookID)
        queue = self.listBookReserve(bookID)
        memberID = int(memberID)
        bookID = int(bookID)
        for res in queue:
            if res.memberID == memberID:
                raise MemberAlreadyInQueue("Member already has a reservation for this book")

        reservation = Reservation(
            memberID= memberID,
            bookID= bookID,
            startDate= date.today(),
            inQueue= len(queue) + 1
        )
        self.dataWrapper.registerReserve(reservation)
        return reservation

    def listBookReserve(self, bookID: str) -> list[Reservation]:
        """Lists active reservations for a book, oldest first"""
        self.bookLogic2.infoBook(bookID)
        bookID = int(bookID)
        resi = self.dataWrapper.listBookReserve()
        result = []
        for res in resi:
            if res.bookID == bookID and res.status == Reservation.ACTIVE:
                if res.expirationDate == None:
                    result.append(res)
                elif date.today() < res.expirationDate:
                    result.append(res)
        return result
          
    def listMemberReserve(self, memberID: str) -> list[Reservation]:
        """Lists active reservations for a member."""
        self.memberLogic.infoMember(memberID)
        resi = self.dataWrapper.listMemberReserve()
        memberID = int(memberID)
        result = []
        for res in resi:
            if res.memberID == memberID and res.status == Reservation.ACTIVE:
                result.append(res)
        return result
    
    def cancelReserve(self, memberID: str, bookID: str) -> Reservation:
        """Cancels a member's active reservation for a book."""
        for reservation in self.listMemberReserve(memberID):
            if reservation.bookID == bookID:
                reservation.status = Reservation.CANCELLED
                self.dataWrapper.updateReserve(reservation)
                return reservation
        raise NotFoundError("No active reservation found for that member and book")
    
    def notifyCopyAvailable(self, bookID: str) -> Reservation | None:
        """Called when a copy of a book is available, sets expiration date for the first waiting reservation."""
        for reservation in self.listBookReserve(bookID):
            if reservation.expirationDate is None:
                reservation.expirationDate = date.today() + timedelta(days= reservation.RESERVATION_PERIOD)
                self.dataWrapper.updateReserve(reservation)
                return reservation