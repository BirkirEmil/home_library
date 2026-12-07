from models.member import Member
from data.DataWrapper import DataWrapper

class MemberLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

#-----------------------------------------------------------------------------------------------------

    def registerMember(self, member: Member):
        members = self.dataWrapper.listMembers()

        for existMember in members:
            if existMember.memberPhone == members.memberPhone:
                return "phone"

            if existMember.memberEmail == members.memberEmail:
                return "email"

        return self.dataWrapper.registerMember(member)
    
#-----------------------------------------------------------------------------------------------------

    def listMembers(self):
        return self.dataWrapper.listMembers()

#-----------------------------------------------------------------------------------------------------

    def infoMember(self, memberID: Member):
        return self.dataWrapper.infoMember()

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
        members = self.dataWrapper.listMembers()

        for existMember in members:
            if existMember.memberPhone == members.memberPhone:
                return "phone"

            if existMember.memberEmail == members.memberEmail:
                return "email"

        return self.dataWrapper.editMember(member)

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDMember(self, memberID: int):
        member = self.dataWrapper.infoMember(memberID)

        if member is not None:
            return True
        return False