from models.reservation import Reservation
from data.DataWrapper import DataWrapper
from datetime import date, timedelta

class ReservationLogic:
    def __init__(self, dataWrapper : DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        """Registers a member's reservation for a book"""
        queue = self.listBookReserve(bookID)
        reservation = Reservation(memberID, bookID, date.today(), len(queue)+1, True)

        self.dataWrapper.registerReserve(reservation)
        return reservation

    def listBookReserve(self, bookID: int) -> list[Reservation]:
        """Lists active reservations for a book, oldest first"""
        return self.dataWrapper.listBookReserve(bookID)
    
    def listMemberReserve(self, memberID: int) -> list[Reservation]:
        """Lists active reservations for a member"""
        return self.dataWrapper.listMemberReserve(memberID)
    
    def cancelReserve(self, memberID: int, bookID: int) -> None:
        """Cancels a member's active reservation for a book"""
        #stuuuffff
        #CANCELLED ætti að vera status option
        reservation.reservationStatus = Reservation.CANCELLED
        self.dataWrapper.cancelReserve(memberID, bookID)
