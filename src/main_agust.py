from ui.MainMenuUI import MainMenuUI

print("Initiating programme!")

def main() -> None:
    """Create the main menu and runs it"""
    menu: MainMenuUI = MainMenuUI()
    menu.menuMainMenu()

if __name__ == "__main__":
    main()