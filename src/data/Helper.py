from pathlib import Path
import json

class Helpers:
    """Helper functions for Json.
    Help with reading and writing into Json files.
    """

    def _readFile(self, fileName: str) -> list[dict]:
        """VANTAR"""
        fileStructure = Path(__file__).parent.parent.parent / "dataFiles"
        with open(f"{fileStructure}/{fileName}",
                    "r", newline="", encoding="utf-8")as read_file:
            return json.load(read_file)

    def _writeFile(self, fileName: str, writeData: dict) -> None:
        """VANTAR"""
        fileStructure = Path(__file__).parent.parent.parent / "dataFiles"
        with open(f"{fileStructure}/{fileName}",
                     "w", newline="", encoding="utf-8")as write_file:
            json.dump(writeData, write_file, indent=4, ensure_ascii=False)
