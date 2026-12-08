from models.member import Member
import json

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
        with open("jsonData/member.json", "w", newline="", encoding="utf-8") as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)

#-----------------------------------------------------------------------------------------------------

    def saveMember(self, member: Member):
        existingmembers = self.readFile()

        newMemberID = 0
        for memberName in existingmembers.items():
            newMemberID += 1
        member.memberID = newMemberID + 1
        existingMembers[member.memberID] = {"Name": member.memberName,
                                            "Phone": member.memberPhone,
                                            "Email": member.memberEmail,
                                            "Loans": []}
        self._writeFile(existingMember)
        return branch
        
#-----------------------------------------------------------------------------------------------------

    def updateMember(self, newMemberInfo: Member):
        members = self.readFile()

        for memberIdentifier, member in members.items():
            if memberIdentifier == str(newMemberInfo.memberID):
                
                member["Name"] = newMemberInfo.memberName
                member["Phone"] = newMemberInfo.memberPhone
                member["Email"] = newMemberInfo.memberEmail
                
                self._writeFile(members)
                return newMemberInfo

#-----------------------------------------------------------------------------------------------------

    """Get info of one member"""
    def loadMember(self, memberID: int):
        members = self.readFile()

        for memberIdentifier, member in members.items():
            if memberIdentifier == memberID:
                member = Member(memberID = memberIdentifier,
                                memberName = member["name"],
                                memberPhone = member["phone"],
                                memberEmail = member["email"])
                return member
            else:
                raise NotFoundError("ID does not exist, please try again")

#-----------------------------------------------------------------------------------------------------

    def loadMembers(self):
        members = self.readFile()
        memberList = []

        for memberID, memberInfo in members.items():
            member = Member(memberName = memberInfo["name"],
                            memberPhone = memberInfo["phone"],
                            memberEmail = memberInfo["email"],
                            memberID = memberID)
            memberList.append(member)
        return memberList