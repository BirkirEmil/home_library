from models.member import Member
from models.exceptions import NotFoundError
from data.Helper import Helpers

class MemberData:
    """Saves member information to member file and retrieves information and returns to logic layer"""

    def __init__(self) -> None:
        self.helpers = Helpers()
        self.fileName = "members.json"

    def _fromDict(self, member: Member) -> Member:
        """Creates a Member from a dictionary."""
        return Member(memberName = member["Name"],
                      memberPhone = member["Phone"],
                      memberEmail = member["Email"],
                      memberID = member["ID"])

    def _toDict(self, member: Member) -> Member:
        """Turns a member into a dictionary"""
        return {"Name": member.memberName,
                "Phone": member.memberPhone,
                "Email": member.memberEmail,
                "ID": member.memberID,
                "Loans": []}

    def saveMember(self, member: Member) -> Member:
        """Saves the information about a new Member into a file."""

        saved = self.helpers._readFile(self.fileName)

        newMemberID = 0
        for existingMember in saved:
            newMemberID += 1
        member.memberID = newMemberID + 1

        saved.append(self._toDict(member))

        self.helpers._writeFile(self.fileName, saved)
        return member

    def updateMember(self, newMemberInfo: Member) -> Member:
        """Updates a specific Member with new information"""

        saved = self.helpers._readFile(self.fileName)

        for i in range (len(saved)):
            member = saved[i]
            if member["ID"] == newMemberInfo.memberID:
                saved[i] = self._toDict(newMemberInfo)

                self.helpers._writeFile(self.fileName, saved)

                return newMemberInfo
        raise NotFoundError("Member not found")

    def loadMembers(self, memberID: int = 0) -> Member | list[Member]:
        """Reads and returns information about all Members if memberID = 0 or a specifick member if id is found in file, if nether pply then error meggige."""

        memberList = []
        for member in self.helpers._readFile(self.fileName):
            if memberID != 0 and memberID == member["ID"]:
                #return self._fromDict(member)
                #memberList.append(self._fromDict(member))
                return [self._fromDict(member)]
            else:
                memberList.append(self._fromDict(member))

        if memberID != 0:
            raise ValueError("Member does not exist")

        return memberList