from models.reservation import Reservation
import json
from datetime import date
from models.exceptions import NotFoundError

class ReservationData:

    reservationCache:list = None

    def __init__(self):
        pass        
    
    def saveReserve(self, reservation):
        """Adds a new reservation to the end of the file"""
        saved = self._readFile()
        saved.append(self._toDict(reservation))
        self._writeFile(saved)
        return reservation
        
    def loadBookReserve(self):
        """Gets active reservations for a book, oldest first"""
        result = []
        # NOTE: replace with enumerate in UI
        position = 1
        for res in self._readFile():
            #if res["bookID"] == bookID and res["status"] == Reservation.ACTIVE:
            reservation = self._fromDict(res)
            reservation.inQueue = position
            position += 1
            result.append(reservation)
        return result

    
    def loadMemberReserve(self, memberID):
        """Gets active reservations for a member"""
        result = []
        for res in self._readFile():
            if res["memberID"] == memberID and res["status"] == Reservation.ACTIVE:
                result.append(self._fromDict(res))
        return result
        
    def updateReserve(self, reservation):
        """Replaces a member's active resesrvation with updated one (used when cancelling)"""
        saved = self._readFile()
        for i in range (len(saved)):
            res = saved[i]
            if res["memberID"] == reservation.memberID and res["bookID"] == reservation.bookID and res["status"] == Reservation.ACTIVE:
               saved[i] = self._toDict(reservation)
               self._writeFile(saved)
               return reservation
        raise NotFoundError("Reservation not found")

    
#hjálparararar
    def _readFile(self) -> list:
        if self.reservationCache != None:
            return self.reservationCache
        try:
            with open("jsonData/reservations.json", "r", newline="", encoding="utf-8")as file:
                reservationDataJSON = json.load(file)
            self.reservationCache = reservationDataJSON
            return reservationDataJSON
        except FileNotFoundError:
            return []

    def _writeFile(self, saved):
        with open("jsonData/reservations.json", "w", encoding="utf-8") as file:
            json.dump(saved, file, indent=4, ensure_ascii=False)
        self.reservationCache = saved

    def _toDict(self, reservation):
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
    def _fromDict(self, res):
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
