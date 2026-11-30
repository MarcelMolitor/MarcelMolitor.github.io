"""Download the six public PDB mmCIF inputs without overwriting local files."""
from pathlib import Path
from urllib.request import urlopen
import hashlib

ROOT = Path(__file__).resolve().parent
IDS = ("9TC7", "9TC8", "9TC9", "9GE2", "9GE3", "8ZX4")

def main():
    for pdb in IDS:
        path = ROOT / f"{pdb} (1).cif"
        if path.exists():
            data = path.read_bytes()
        else:
            with urlopen(f"https://files.rcsb.org/download/{pdb}.cif", timeout=90) as response:
                data = response.read()
        if not data.lstrip().upper().startswith(f"DATA_{pdb}".encode()):
            raise ValueError(f"{pdb}: unexpected mmCIF header")
        if not path.exists():
            with path.open("xb") as f:
                f.write(data)
        print(pdb, len(data), hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    main()
