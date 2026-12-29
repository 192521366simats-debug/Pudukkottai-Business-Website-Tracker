import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
DATA_FILE = PROJECT_DIR / "data" / "businesses.local.csv"
FIELDS = [
    "business_name",
    "locality",
    "website_status",
    "website_url",
    "next_outreach_step",
    "last_updated",
]


def main():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(FIELDS)

    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        businesses = list(csv.DictReader(file))

    if not businesses:
        print("No businesses yet. The tracker is ready for its first record.")
        return

    for business in businesses:
        print(f"\n{business['business_name']}")
        print(f"  Area: {business['locality']}")
        print(f"  Website status: {business['website_status']}")
        print(f"  Website: {business['website_url'] or 'Not listed'}")
        print(f"  Next outreach step: {business['next_outreach_step']}")
        print(f"  Last updated: {business['last_updated']}")


if __name__ == "__main__":
    main()

