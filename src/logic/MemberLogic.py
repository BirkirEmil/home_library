from models.member import Member
from data.DataWrapper import DataWrapper
from models.exceptions import NotFoundError, AlreadyExistsError
import re

class MemberLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

#-----------------------------------------------------------------------------------------------------

    def registerMember(self, member: Member):
        """Registers a new member and adds them to Members. """
        members = self.dataWrapper.listMembers()

        if not member.memberPhone.isdigit() or len(member.memberPhone) != 7:
            raise ValueError("Phone number must contain exactly 7 digits!")

        if not re.match(r"[^@]+@[^@]+\.[^@]+", member.memberEmail):
            raise ValueError("Please enter a valid email address!")

        return self.dataWrapper.registerMember(member)
    
#-----------------------------------------------------------------------------------------------------

    def listMembers(self):
        """Returns a list of all registered members."""
        return self.dataWrapper.listMembers()

#-----------------------------------------------------------------------------------------------------

    def infoMember(self, memberID: Member):
        """Gets a list with information about all Members.
                Goes through the list of members, finds the right one and returns it.
                """
        try:
           return self.dataWrapper.infoMember(memberID)

        except NotFoundError:
            return None

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
        """Recieves information about what to change, changes it and sends the changes.
                Does not need to touch the information being passed along.
                """
        members = self.dataWrapper.listMembers()

        if not member.memberPhone.isdigit() or len(member.memberPhone) != 7:
            raise ValueError("Phone number must contain exactly 7 digits!")

        if not re.match(r"[^@]+@[^@]+\.[^@]+", member.memberEmail):
            raise ValueError("Please enter a valid email address!")

        return self.dataWrapper.editMember(member)

#-----------------------------------------------------------------------------------------------------

    def existsMemberIDMember(self, memberID: int):
        """Checking wether the member alredy exists by inputing his member ID."""
        try:
            self.dataWrapper.infoMember(memberID)
            return True

        except NotFoundError:
            return False
