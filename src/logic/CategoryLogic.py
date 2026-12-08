from models.category import Category


class CategoryLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def registerCategory(self, category: Category):
        return self.dataWrapper.registerCategory(category)

    def listCategories(self):
        return self.dataWrapper.listCategories()

    def editCategory(self, currentCategoryName, newCategoryName):
        return self.dataWrapper.editCategory(currentCategoryName, newCategoryName)
