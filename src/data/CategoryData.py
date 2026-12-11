from models.category import Category
import json


class CategoryData:
    def __init__(self) -> None:
        pass

    def loadCategory(self) -> list[Category]:
        """Reads and returns all categories."""
        try:
            with open("jsonData/categories.json", encoding="utf-8") as file:
                savedCategories = json.load(file)
        except FileNotFoundError:
            return []

        categories = []
        for savedCategory in savedCategories:
            category = Category(categoryName=savedCategory["categoryName"])
            categories.append(category)

        return categories

    def saveCategory(self, category: Category) -> Category:
        """Saves new category to file."""
        categories = self.loadCategory()

        for savedCategory in categories:
            if (
                savedCategory.categoryName.casefold()
                == category.categoryName.casefold()
            ):
                raise ValueError("This Category alredy exists.")

        categories.append(category)
        self.writeCategories(categories)
        return category

    def updateCategory(self, currentCategoryName: str, newCategoryName: str) -> bool:
        """Updates the category name and saves it to the file.
        Returns False if the category is missing or the new name is already in use.
        """
        categories = self.loadCategory()
        selectedCategory = None

        for category in categories:
            if category.categoryName.casefold() == currentCategoryName.casefold():
                selectedCategory = category

            elif category.categoryName.casefold() == newCategoryName.casefold():
                return False

        if selectedCategory is None:
            return False

        selectedCategory.categoryName = newCategoryName
        self.writeCategories(categories)
        return True

    def writeCategories(self, categories: Category) -> Category:
        """Overwrite categories.json with the given category names."""
        categoriesToSave = []
        for category in categories:
            categoriesToSave.append({"categoryName": category.categoryName})

        with open("jsonData/categories.json", "w", encoding="utf-8") as file:
            json.dump(categoriesToSave, file, indent=4, ensure_ascii=False)
