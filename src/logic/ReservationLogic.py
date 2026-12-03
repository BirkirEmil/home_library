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

        pass
    def listBookReserve(self):
        pass
    def listMemberReserve(self):
        pass
    def cancelReserve(self):
        pass