"""Structural checks for the notebook and the committed snapshots.

Stdlib only so CI needs no dependency install.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_COLUMNS = {
    "market_cap_usd",
    "price_usd",
    "percent_change_1h",
    "percent_change_24h",
    "percent_change_7d",
    "available_supply",
    "symbol",
}


def check_notebook() -> None:
    nb = json.loads((ROOT / "notebook.ipynb").read_text())
    assert nb.get("nbformat") == 4, nb.get("nbformat")
    cells = nb["cells"]
    code_cells = [c for c in cells if c["cell_type"] == "code"]
    md_cells = [c for c in cells if c["cell_type"] == "markdown"]
    assert cells, "notebook has no cells"
    assert code_cells, "notebook has no code cells"
    assert md_cells, "notebook has no explanatory markdown"
    assert any("source" in c for c in cells), "cell missing source"
    print(f"notebook: {len(cells)} cells ({len(code_cells)} code, {len(md_cells)} markdown)")


def check_snapshots() -> None:
    for name in ("coinmarketcap_06122017.csv", "coinmarketcap_06012018.csv"):
        path = ROOT / "datasets" / name
        with path.open(newline="") as fh:
            rows = list(csv.DictReader(fh))
        assert rows, f"{name} has no rows"
        missing = EXPECTED_COLUMNS - set(rows[0])
        assert not missing, f"{name} missing columns: {sorted(missing)}"
        print(f"{name}: {len(rows)} rows, {len(rows[0])} columns")


def main() -> int:
    check_notebook()
    check_snapshots()
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
