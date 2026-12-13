import csv
import hashlib
import sys
from pathlib import Path

MANIFEST = Path("manifests/ingested_files.csv")

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()

def check_file(filename):
    file_path = Path(filename)

    if not file_path.exists():
        print("FILE NOT FOUND")
        return 1

    file_hash = calculate_hash(file_path)

    with MANIFEST.open("r", newline="") as file:
        records = csv.DictReader(file)

        for record in records:
            if record["filename"] == file_path.name:
                if record["sha256"] == file_hash:
                    print("DUPLICATE")
                    return 2
                else:
                    print("CONFLICT")
                    return 3

    print("NEW")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 check_duplicate.py FILE")
        sys.exit(1)

    sys.exit(check_file(sys.argv[1]))
