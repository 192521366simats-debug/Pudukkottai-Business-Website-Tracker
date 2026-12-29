import csv
from datetime import date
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


def prepare_data_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(FIELDS)


def add_business():
    print("\nAdd a business")
    business_name = input("Business name: ").strip()
    locality = input("Area or locality: ").strip()

    if not business_name or not locality:
        print("Business name and area are required.")
        return

    while True:
        website_status = input(
            "Website status (unknown / has website / no website): "
        ).strip().lower()
        if website_status in {"unknown", "has website", "no website"}:
            break
        print("Please enter: unknown, has website, or no website.")

    website_url = input("Public website URL, or leave blank: ").strip()
    next_step = input("Next outreach step: ").strip()

    record = {
        "business_name": business_name,
        "locality": locality,
        "website_status": website_status,
        "website_url": website_url,
        "next_outreach_step": next_step,
        "last_updated": date.today().isoformat(),
    }

    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(record)

    print("Business saved to your local data file.")


def view_businesses():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        businesses = list(csv.DictReader(file))

    if not businesses:
        print("\nNo businesses yet.")
        return

    for business in businesses:
        print(f"\n{business['business_name']}")
        print(f"  Area: {business['locality']}")
        print(f"  Website status: {business['website_status']}")
        print(f"  Website: {business['website_url'] or 'Not listed'}")
        print(f"  Next outreach step: {business['next_outreach_step']}")
        print(f"  Last updated: {business['last_updated']}")


def main():
    prepare_data_file()

    while True:
        print("\nPudukkottai Business Website Tracker")
        print("1. Add a business")
        print("2. View businesses")
        print("3. Exit")
        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            add_business()
        elif choice == "2":
            view_businesses()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()

