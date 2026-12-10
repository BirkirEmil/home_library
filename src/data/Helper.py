import json

class Helpers:
    """Helper functions for Json.
    Help with reading and writing into Json files.
    """

    def _readFile(self, fileName: str) -> dict:
            try:
                with open(f"{fileName}", "r", newline="", encoding="utf-8")as read_file:
                    branchDataJSON = json.load(read_file)
                return branchDataJSON
            except FileNotFoundError as error:
                print(error)


    def _writeFile(self, fileName: str, writeData: dict) -> None:
        with open(f"{fileName}", "w", newline="", encoding="utf-8")as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)