from models.reservation import Reservation
import json
from datetime import date
from models.exceptions import NotFoundError
from data.Helper import Helpers

class ReservationData:

    reservationCache:list = None

    def __init__(self):
        self.fileName = "reservations.json"
        self.helpers = Helpers()
    
    def saveReserve(self, reservation: Reservation) -> Reservation:
        """Adds a new reservation to the end of the file."""
        saved = self.helpers._readFile(self.fileName)
        saved.append(self._toDict(reservation))
        self.helpers._writeFile(self.fileName, saved)
        return reservation
        
    def loadBookReserve(self) -> list[Reservation]:
        """Gets active reservations for a book, oldest first."""
        result = []
        # NOTE: replace with enumerate in UI
        position = 1
        for res in self.helpers._readFile(self.fileName):
            reservation = self._fromDict(res)
            reservation.inQueue = position
            position += 1
            result.append(reservation)
        return result

    
    def loadMemberReserve(self):
        """Gets active reservations for a member."""
        result = []
        for res in self.helpers._readFile(self.fileName):
            #if res["memberID"] == memberID and res["status"] == Reservation.ACTIVE:
            result.append(self._fromDict(res))
        return result
        
    def updateReserve(self, reservation: Reservation) -> Reservation:
        """Replaces a member's active resesrvation with updated one (used when cancelling)."""
        saved = self.helpers_readFile(self.fileName)
        for i in range (len(saved)):
            res = saved[i]
            if res["memberID"] == reservation.memberID and res["bookID"] == reservation.bookID and res["status"] == Reservation.ACTIVE:
               saved[i] = self._toDict(reservation)
               self.helpers._writeFile(self.fileName, saved)
               return reservation
        raise NotFoundError("Reservation not found")

    
#hjálparararar
    # def _readFile(self) -> list:
    #     """Returns reservations already loaded or reads them from the file."""
    #     if self.reservationCache != None:
    #         return self.reservationCache
    #     with open(self.resFile, "r", newline="", encoding="utf-8")as file:
    #         resDataJSON = json.load(file)
    #     self.reservationCache = resDataJSON
    #     return resDataJSON


    # def _writeFile(self, saved):
    #     """Saves the updated reservations to the file."""
    #     with open(self.resFile, "w", encoding="utf-8") as file:
    #         json.dump(saved, file, indent=4, ensure_ascii=False)
    #     self.reservationCache = saved

    def _toDict(self, reservation: Reservation) -> dict:
        """Turns a reservation into a dictionary and its dates into strings."""
        #isoformat eða dd/mm/yy ????
        expiration = None
        if reservation.expirationDate is not None:
            expiration = reservation.expirationDate.isoformat()
        return {
            "memberID": reservation.memberID,
            "bookID": reservation.bookID,
            "startDate": reservation.startDate.isoformat(),
            "status": reservation.status,
            "expirationDate": expiration,
        }
    def _fromDict(self, res: dict) -> Reservation:
        """Creates a Reservation from a dictionary and converts the date strings back to dates."""
        expiration = None
        if res["expirationDate"] is not None:
            expiration = date.fromisoformat(res["expirationDate"])
        return Reservation(
            memberID= res["memberID"],
            bookID= res["bookID"],
            startDate= date.fromisoformat(res["startDate"]),
            status= res["status"],
            expirationDate= expiration
        )
