from pathlib import Path
import json

class Helpers:
    """Helper functions for Json.
    Help with reading and writing into Json files.
    """

    def _readFile(self, fileName: str) -> list[dict]:
            try:
                fileStructure = Path(__file__).parent.parent.parent / "dataFiles"
                with open(f"{fileStructure}/{fileName}",
                            "r", newline="", encoding="utf-8")as read_file:
                    return json.load(read_file)
            except FileNotFoundError:
                raise FileNotFoundError("Json file is missing")


    def _writeFile(self, fileName: str, writeData: dict) -> None:
        fileStructure = Path(__file__).parent.parent.parent / "dataFiles"
        with open(f"{fileStructure}/{fileName}",
                     "w", newline="", encoding="utf-8")as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)
