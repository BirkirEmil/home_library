from models.member import Member
from data.DataWrapper import DataWrapper
from models.exceptions import NotFoundError
import re


class MemberLogic:
    """Sorts and edits member data and sends to the data layer for saving and the UI layer to display"""

    def __init__(self, dataWrapper: DataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def _validPhone(self, memberPhone: str) -> bool:
        """Checks if phone number is all digits and the length of 7"""
        return memberPhone.isdigit() and len(memberPhone) == 7

    def _validEmail(self, memberEmail: str) -> bool:
        """Checks if an email address is legit / valid."""
        return re.match(r"[^@]+@[^@]+\.[^@]+", memberEmail)

    def _isDigit(self, inputs: str) -> bool:
        """Checks if an input is a digit / int"""
        return inputs.isdigit()

    def registerMember(self, member: Member) -> Member:
        """Registers a new member and adds them to Members."""
        members: list[Member] = self.dataWrapper.listMembers()

        if not self._validPhone(member.memberPhone):
            raise ValueError("Phone number must contain exactly 7 digits!")

        if not self._validEmail(member.memberEmail):
            raise ValueError("Please enter a valid email address!")

        return self.dataWrapper.registerMember(member)

    def listMembers(self) -> list[Member]:
        """Gets and returns information about all members.
        Does not need to touch the information being passed along."""

        return self.dataWrapper.listMembers()

    def infoMember(self, memberID: str) -> Member:
        """Gets a list with information about all members.
        Goes through the list of members, finds the right one and returns it."""

        members: list[Member] = self.dataWrapper.listMembers()

        if not self._isDigit(memberID):
            raise ValueError("Please enter a valid ID!")
        
        memberID = int(memberID)

        return self.dataWrapper.infoMember(memberID)

        for member in members:
            if member.memberID == memberID:
                return member

        raise NotFoundError("ID does not exist, please try again")

    def editMember(self, member: Member) -> Member:
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along."""

        members: list[Member] = self.dataWrapper.listMembers()

        if not self._validPhone(member.memberPhone):
            raise ValueError("Phone number must contain exactly 7 digits!")

        if not self._validEmail(member.memberEmail):
            raise ValueError("Please enter a valid email address!")

        return self.dataWrapper.editMember(member)