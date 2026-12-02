class Category():
    """Reprisents thematical distinctions between books in the system"""
    def __init__(
        self,
        categoryName: str,
<<<<<<< HEAD
        categoryID: str,
        subcategory: str
=======
        subCategory: str = None
>>>>>>> origin/main
    ) -> None:
        self.categoryName = categoryName
        self.subCategory = subCategory