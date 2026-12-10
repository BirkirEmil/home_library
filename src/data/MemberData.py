from models.member import Member
import json
from models.exceptions import NotFoundError
from data.Helper import Helpers
from models.loan import Loan

class MemberData:
    def __init__(self):
        self.helpers = Helpers()
        self.fileName = "members.json"

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member) -> Member:
        """Saves the information about a new Member into a file."""

        existingMembers: list[dict[str, str, str, int, list[Loans]]] = self.helpers._readFile(self.fileName)

        existingMembers[int(member.memberID)] = {"Name": member.memberName,
                                                 "Phone": member.memberPhone,
                                                 "Email": member.memberEmail,
                                                 "ID": int(member.memberID),
                                                 "Loans": []}
        
        self.helpers._writeFile(self.fileName, existingMembers)
        return member
        

        # members = self.helpers._readFile(self.fileName)

        # newMemberID = 0
        # for existingMember in members:
        #     newMemberID += 1
        # member.memberID = newMemberID + 1

        # newMember = {"Name": member.memberName,
        #              "Phone": member.memberPhone,
        #              "Email": member.memberEmail,
        #              "ID": member.memberID,
        #              "Loans": []}
        # members.append(newMember)
        # self.helpers._writeFile(self.fileName, members)
        # return member
#-----------------------------------------------------------------------------------------------------

    def updateMember(self, newMemberInfo) -> Member:
        """Updates a specific Member with new information."""

        members: list[dict[str, str, str, int, list[Loans]]] = self.helpers._readFile(self.fileName)

        member: Member = members[int(newMemberInfo.memberID)]
        member["Name"] = newMemberInfo.memberName
        member["Phone"] = newMemberInfo.memberPhone
        member["Email"] = newMemberInfo.memberEmail

        self.helpers._writeFile(self.fileName, members)
        return newMemberInfo


        # members = self.helpers._readFile(self.fileName)

        # for member in members:
        #     if member["ID"] == int(newMemberInfo.memberID):
        #         member["Name"] = newMemberInfo.memberName
        #         member["Phone"] = newMemberInfo.memberPhone
        #         member["Email"] = newMemberInfo.memberEmail
                
        #         self.helpers._writeFile(self.fileName, members)
        #         return newMemberInfo

        # raise NotFoundError("ID does not exist, please try again")

#-----------------------------------------------------------------------------------------------------

    def loadMembers(self) -> list[Members]:
        """Reads and returns information about all Members."""

        memberList: list[None] = []
        members: list[dict[str, str, str, int, list[Loans]]] = self.helpers._readFile(self.fileName)
        
        for memberInfo in members:
            member = Member(memberID = memberInfo["ID"],
                            memberName = memberInfo["Name"],
                            memberPhone = memberInfo["Phone"],
                            memberEmail = memberInfo["Email"])
            memberList.append(member)
        return memberList


        # members = self.helpers._readFile(self.fileName)
        # memberList = []

        # for memberInfo in members:
        #     member = Member(memberID = memberInfo["ID"],
        #                     memberName = memberInfo["Name"],
        #                     memberPhone = memberInfo["Phone"],
        #                     memberEmail = memberInfo["Email"])
        #     memberList.append(member)
        # return memberList