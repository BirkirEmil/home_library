from models.member import Member
import json
from models.exceptions import NotFoundError
from data.Helper import Helpers

class MemberData:
    def __init__(self):
        self.helpers = Helpers()
        self.fileName = "members.json"

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member: Member):
        members = self.helpers._readFile(self.fileName)

        newMemberID = 0
        for existingMember in members:
            newMemberID += 1
        member.memberID = newMemberID + 1

        newMember = {"Name": member.memberName,
                     "Phone": member.memberPhone,
                     "Email": member.memberEmail,
                     "ID": member.memberID,
                     "Loans": []}
        members.append(newMember)
        self.helpers._writeFile(self.fileName, members)
        return member
        
#-----------------------------------------------------------------------------------------------------

    def updateMember(self, newMemberInfo: Member):
        members = self.helpers._readFile(self.fileName)

        for member in members:
            if member["ID"] == int(newMemberInfo.memberID):
                member["Name"] = newMemberInfo.memberName
                member["Phone"] = newMemberInfo.memberPhone
                member["Email"] = newMemberInfo.memberEmail
                
                self.helpers._writeFile(self.fileName, members)
                return newMemberInfo

        raise NotFoundError("ID does not exist, please try again")

#-----------------------------------------------------------------------------------------------------

    """Get info of one member"""
    def loadMember(self, memberID: int):
        members = self.helpers._readFile(self.fileName)

        for member in members:
            if member["ID"] == int(memberID):
                member = Member(memberID = member["ID"],
                                memberName = member["Name"],
                                memberPhone = member["Phone"],
                                memberEmail = member["Email"])
                return member

        raise NotFoundError("ID does not exist, please try again")

#-----------------------------------------------------------------------------------------------------

    def loadMembers(self):
        members = self.helpers._readFile(self.fileName)
        memberList = []

        for memberInfo in members:
            member = Member(memberID = memberInfo["ID"],
                            memberName = memberInfo["Name"],
                            memberPhone = memberInfo["Phone"],
                            memberEmail = memberInfo["Email"])
            memberList.append(member)
        return memberList
        