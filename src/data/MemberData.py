from models.member import Member
import json
from models.exceptions import NotFoundError

class MemberData:
    def __init__(self):
        pass

#-----------------------------------------------------------------------------------------------------

    def _readFile(self) -> dict:
        try:
            with open("jsonData/members.json", "r", newline="", encoding="utf-8") as read_file:
                branchDataJSON = json.load(read_file)
            return branchDataJSON
        except FileNotFoundError:
            raise FileNotFoundError("Json file is missing")

    def _writeFile(self, writeData: dict) -> None:
        with open("jsonData/members.json", "w", newline="", encoding="utf-8") as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member: Member):
        members = self._readFile()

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
        self._writeFile(members)
        return member
        
#-----------------------------------------------------------------------------------------------------

    def updateMember(self, newMemberInfo: Member):
        members = self._readFile()

        for member in members:
            if member["ID"] == int(newMemberInfo.memberID):
                member["Name"] = newMemberInfo.memberName
                member["Phone"] = newMemberInfo.memberPhone
                member["Email"] = newMemberInfo.memberEmail
                
                self._writeFile(members)
                return newMemberInfo

        raise NotFoundError("ID does not exist, please try again")

#-----------------------------------------------------------------------------------------------------

    """Get info of one member"""
    def loadMember(self, memberID: int):
        members = self._readFile()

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
        members = self._readFile()
        memberList = []

        for memberInfo in members:
            member = Member(memberID = memberInfo["ID"],
                            memberName = memberInfo["Name"],
                            memberPhone = memberInfo["Phone"],
                            memberEmail = memberInfo["Email"])
            memberList.append(member)
        return memberList
        