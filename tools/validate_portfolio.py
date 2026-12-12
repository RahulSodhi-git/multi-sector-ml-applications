"""Dependency-free structural validation for the multi-sector ML portfolio."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SECTORS = {
    "healthcare-drug-classification": ["Drugclassification.ipynb", "drug200.csv"],
    "battery-anomaly-detection": ["batterytechmodels.ipynb"],
    "real-estate-forecasting": ["House_price_prediction.ipynb", "train.csv", "test.csv"],
}
SECRET_PATTERN = re.compile(
    r"(?i)(api[_-]?key|client[_-]?secret|access[_-]?token|password)\s*[:=]\s*['\"][^'\"]{8,}"
)


def validate_notebook(path: Path) -> None:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4:
        raise ValueError(f"{path}: expected notebook format 4")
    cells = notebook.get("cells")
    if not isinstance(cells, list) or not cells:
        raise ValueError(f"{path}: notebook has no cells")
    source = "\n".join("".join(cell.get("source", [])) for cell in cells)
    if SECRET_PATTERN.search(source):
        raise ValueError(f"{path}: possible embedded credential")


def main() -> None:
    notebooks = 0
    for sector, required_files in SECTORS.items():
        directory = ROOT / "sectors" / sector
        if not directory.is_dir():
            raise FileNotFoundError(f"Missing sector directory: {directory}")
        for relative in required_files:
            path = directory / relative
            if not path.is_file():
                raise FileNotFoundError(f"Missing required file: {path}")
        for path in directory.glob("*.ipynb"):
            validate_notebook(path)
            notebooks += 1
    if notebooks != 3:
        raise ValueError(f"Expected 3 notebooks, found {notebooks}")
    print(f"Validated {len(SECTORS)} sectors and {notebooks} notebooks.")


if __name__ == "__main__":
    main()
