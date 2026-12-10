from pathlib import Path
import json

files = Path.cwd()

print(files)
print(files.parent)
print(files.parent / "dataFiles")
fileStructure = Path.cwd().parent / "dataFiles"
print(fileStructure)
input()

class Helpers:
    """Helper functions for Json.
    Help with reading and writing into Json files.
    """

    def _readFile(self, fileName: str) -> dict:
            try:
                fileStructure = Path.cwd().parent / "dataFiles"
                with open(f"{fileStructure}/{fileName}",
                            "r", newline="", encoding="utf-8")as read_file:
                    return json.load(read_file)
            except FileNotFoundError:
                raise FileNotFoundError("Json file is missing")


    def _writeFile(self, fileName: str, writeData: dict) -> None:
        fileStructure = Path.cwd().parent / "dataFiles"
        with open(f"{fileStructure}/{fileName}",
                     "w", newline="", encoding="utf-8")as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)
