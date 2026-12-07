from models.member import Member
import json

class MemberData:
    def __init__(self):
        pass

#-----------------------------------------------------------------------------------------------------

    def readFile(self):
        with open("jsonData/memberData.json", "r", newline="", encoding="utf-8") as read_file:
            memberDataJSON = json.load(read_file)

        return memberDataJSON

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member: Member):
        members = self.readFile()
        

#-----------------------------------------------------------------------------------------------------

    def updateMember(self, member: Member):
        members = self.readFile()


#-----------------------------------------------------------------------------------------------------

    """Get info of one member"""
    def loadMember(self, memberID: int):
        members = self.readFile()

        # I am lost / not complete
        if memberID in members:
            member = ""
            memberinfo = Member(memberName = member.memberName,
                                memberPhone = member.memberPhone,
                                memberEmail = member.memberEmail,
                                memberID = member.memberID)

        return memberinfo

#-----------------------------------------------------------------------------------------------------

    def loadMembers(self):
        members = self.readFile()
        memberList = []

        for member in members:
            memberAll = Member(memberName = member.memberName,
                               memberPhone = member.memberPhone,
                               memberEmail = member.memberEmail,
                               memberID = member.memberID)
            memberList.append(memberAll)
        return memberList