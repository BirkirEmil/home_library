class Category():
    """Reprisents thematical distinctions between books in the system"""
    def __init__(
        self,
        categoryName: str,
        categoryID: str,
        subcategory: str
    ):
        self.categoryName = categoryName
        self.categoryID = categoryID
        self.subcategory = subcategory