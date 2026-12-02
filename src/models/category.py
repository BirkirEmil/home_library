class Category():
    """Reprisents thematical distinctions between books in the system"""
    def __init__(
        self,
        categoryName: str,
        subCategory: str = None
    ) -> None:
        self.categoryName = categoryName
        self.subCategory = subCategory