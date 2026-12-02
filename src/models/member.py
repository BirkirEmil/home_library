class Member:
    """Initializes Member class module.
    Serves as the base for any functions where member is needed
    """
    def __init__(
        self,
        memberID: str,
        memberName: str,
        memberPhone: str,
        memberEmail: str
        ) -> None:
        self.memberID = memberID
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail

        