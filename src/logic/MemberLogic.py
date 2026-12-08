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
                raise AlreadyExistsError("ERROR: Phone Number enterd already exists!")

            if existMember.memberEmail == members.memberEmail:
                raise AlreadyExistsError("ERROR: Email addres enterd already exists!")

        return self.dataWrapper.registerMember(member)
    
#-----------------------------------------------------------------------------------------------------

    def listMembers(self):
        return self.dataWrapper.listMembers()

#-----------------------------------------------------------------------------------------------------

    def infoMember(self, memberID: Member):
        return self.dataWrapper.infoMember(memberID)

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
        members = self.dataWrapper.listMembers()

        for existMember in members:
            if existMember.memberPhone == members.memberPhone:
                raise AlreadyExistsError("ERROR: Phone Number enterd already exists!")

            if existMember.memberEmail == members.memberEmail:
                raise AlreadyExistsError("ERROR: Email addres enterd already exists!")

        return self.dataWrapper.registerMember(member)

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDMember(self, memberID: int):
        member = self.dataWrapper.infoMember(memberID)

        if member is not None:
            return True
        return False


    # def validID(self, inputs: str) -> int | None:
    #     try:
    #         inputID = int(input(inputs).strip())

    #         if inputID > 0:
    #             return inputID
    #         else:
    #             print("IDs must be greater than 0")
    #     except ValueError:
    #         print("Please enter a valid ID (must be a number)")