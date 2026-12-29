import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "businesses.csv"


def main():
    if not DATA_FILE.exists():
        print(f"Data file not found: {DATA_FILE}")
        return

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
