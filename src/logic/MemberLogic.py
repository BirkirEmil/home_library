from models.member import Member
from data.DataWrapper import DataWrapper
from models.exceptions import NotFoundError, AlreadyExistsError
import re

class MemberLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

#-----------------------------------------------------------------------------------------------------

    def registerMember(self, member: Member):
        members = self.dataWrapper.listMembers()

        if not member.memberPhone.isdigit() or len(member.memberPhone) != 7:
            raise ValueError("Phone number must contain exactly 7 digits!")

        if not re.match(r"[^@]+@[^@]+\.[^@]+", member.memberEmail):
            raise ValueError("Please enter a valid email address!")

        for existMember in members:
            if existMember.memberID != member.memberID:
                if existMember.memberPhone == member.memberPhone:
                    raise AlreadyExistsError("ERROR: Phone Number enterd already exists!")

                if existMember.memberEmail == member.memberEmail:
                    raise AlreadyExistsError("ERROR: Email addres enterd already exists!")

        return self.dataWrapper.registerMember(member)
    
#-----------------------------------------------------------------------------------------------------

    def listMembers(self):
        return self.dataWrapper.listMembers()

#-----------------------------------------------------------------------------------------------------

    def infoMember(self, memberID: Member):
        try:
           return self.dataWrapper.infoMember(memberID)

        except NotFoundError:
            return None

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
        members = self.dataWrapper.listMembers()

        for existMember in members:
            if existMember.memberID != member.memberID:
                if existMember.memberPhone == member.memberPhone:
                    raise AlreadyExistsError("ERROR: Phone Number enterd already exists!")

                if existMember.memberEmail == member.memberEmail:
                    raise AlreadyExistsError("ERROR: Email addres enterd already exists!")

        return self.dataWrapper.editMember(member)

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDMember(self, memberID: int):
        try:
            self.dataWrapper.infoMember(memberID)
            return True

        except NotFoundError:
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