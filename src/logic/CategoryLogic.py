from models.category import Category


class CategoryLogic:
    """Sorts and edits category data and sends to the data layer for saving and the UI layer to display"""
    
    def __init__(self, dataWrapper) -> None:
        self.dataWrapper = dataWrapper

    def registerCategory(self, category: Category) -> Category:
        """Register a new book category."""
        return self.dataWrapper.registerCategory(category)

    def listCategories(self) -> list[Category]:
        """Returns all registered book categories."""
        return self.dataWrapper.listCategories()

    def editCategory(self, currentCategoryName: str, newCategoryName: str) -> bool:
        """Rename an existing book category."""
        return self.dataWrapper.editCategory(currentCategoryName, newCategoryName)