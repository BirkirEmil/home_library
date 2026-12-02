class Member:
    """Initializes Member class module.
    Serves as the base for any functions where member is needed
    """
    def __init__(
        self,
        memberName: str,
        memberPhone: str,
<<<<<<< HEAD
        memberEmail: str
        ) -> None:
        self.memberID = memberID
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail

        
=======
        memberEmail: str,
        memberID: int | None = None
    ) -> None:
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail
        self.memberID = memberID
>>>>>>> origin/main
