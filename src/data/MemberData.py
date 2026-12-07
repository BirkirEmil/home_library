from models.member import Member
import json

class MemberData:
    def __init__(self):
        pass

#-----------------------------------------------------------------------------------------------------

    def readFile(self):
        with open("jsonData/members.json", "r", newline="", encoding="utf-8") as read_file:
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

        for info in members:
            print(info)
            #if info["id"] == memberID:
            #    return info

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