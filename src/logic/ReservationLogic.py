from models.reservation import Reservation
from data.DataWrapper import DataWrapper
from datetime import date
from models.exceptions import LibraryError, NotFoundError, MemberAlreadyInQueue

class ReservationLogic:
    def __init__(self, dataWrapper : DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        '''Registers a member's new reservation for book'''
        if self.dataWrapper.infoMember(memberID) is None: #ehv if not found
            raise NotFoundError(f"No member with ID {memberID}")
        if self.dataWrapper.infoBook(bookID) is None:
            raise NotFoundError(f"No book with ID {bookID}")

        queue = self.listBookReserve(bookID)
        for res in queue:
            if res.memberID == memberID:
                raise MemberAlreadyInQueue("Member already has an active reservation for this book")

        reservation = Reservation(
            memberID= memberID,
            bookID= bookID,
            startDate= date.today(),
            inQueue= len(queue)+1
        )
        self.dataWrapper.registerReserve(reservation)
        return reservation

    def listBookReserve(self, bookID: int) -> list[Reservation]:
        """Lists active reservations for a book, oldest first"""
        return self.dataWrapper.listBookReserve(bookID)
    
    def listMemberReserve(self, memberID: int) -> list[Reservation]:
        """Lists active reservations for a member"""
        return self.dataWrapper.listMemberReserve(memberID)
    
    def cancelReserve(self, memberID: int, bookID: int) -> Reservation:
        '''Cancels a member's active reservation for a book'''
        for reservation in self.listMemberReserve(memberID):
            if reservation.bookID == bookID:
                reservation.status = Reservation.CANCELLED
                self.dataWrapper.cancelReserve(reservation)
                return reservation
        raise NotFoundError(f"No reservation for that book found")