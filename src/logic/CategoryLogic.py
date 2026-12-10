from models.category import Category


class CategoryLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerCategory(self, category: Category):
        """Register a new book category."""
        return self.dataWrapper.registerCategory(category)

    def listCategories(self):
        """Returns all registered book categories."""
        return self.dataWrapper.listCategories()

    def editCategory(self, currentCategoryName, newCategoryName):
        """Rename an existing book category."""
        return self.dataWrapper.editCategory(currentCategoryName, newCategoryName)
