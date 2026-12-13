
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

REQUIRED_COLUMNS = [
    "OrderID", "Date", "Branch",
    "Product", "Quantity", "UnitPrice"
]

ALLOWED_BRANCHES = {
    "delhi": "Delhi",
    "mumbai": "Mumbai",
    "bengaluru": "Bengaluru"
}


def validate_file(filename):
    path = Path(filename)

    # 1. Validate filename
    match = re.fullmatch(
        r"(delhi|mumbai|bengaluru)_(\d{4}-\d{2}-\d{2})\.csv",
        path.name
    )

    if not match:
        raise ValueError("Invalid filename format")

    branch, file_date = match.groups()

    try:
        datetime.strptime(file_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date in filename")

    # 2. Validate CSV contents
    with path.open("r", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError("Incorrect CSV columns")

        count = 0

        for line_number, row in enumerate(reader, start=2):
            count += 1

            # 3. Check missing or extra fields
            if None in row or any(
                value is None or not value.strip()
                for value in row.values()
            ):
                raise ValueError(
                    f"Missing or extra field at line {line_number}"
                )

            # 4. Check branch consistency
            if row["Branch"] != ALLOWED_BRANCHES[branch]:
                raise ValueError(
                    f"Branch mismatch at line {line_number}"
                )

            # 5. Check date consistency
            if row["Date"] != file_date:
                raise ValueError(
                    f"Date mismatch at line {line_number}"
                )

            # 6. Check numeric values
            try:
                quantity = int(row["Quantity"])
                price = float(row["UnitPrice"])
            except ValueError:
                raise ValueError(
                    f"Invalid numeric value at line {line_number}"
                )

            if quantity <= 0 or not (0 < price < float("inf")):
                raise ValueError(
                    f"Quantity or price invalid at line {line_number}"
                )

        if count == 0:
            raise ValueError("CSV contains no records")

    return count


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 validate_csv.py FILE")
        sys.exit(2)

    try:
        records = validate_file(sys.argv[1])
        print(f"VALID: {records} records")
        sys.exit(0)

    except (ValueError, OSError, csv.Error) as error:
        print(f"INVALID: {error}")
        sys.exit(1)
