# Pudukkottai Business Website Tracker

A small Python command-line tool for tracking businesses, website status, and the next outreach step.

## Status

Early version (0.1 prototype). It can add business records and display saved records.

## Requirements

- Python 3
- No extra packages are needed

## Run it

In a terminal opened in the project folder, run:

- Windows: `py tracker.py`
- macOS/Linux: `python3 tracker.py`

Use the menu to add a business, view saved records, update a business's next outreach step, or exit.

## Record fields

The tracker stores the business name, locality, website status, public website URL, next outreach step, and last-updated date. Website status choices are `unknown`, `has website`, and `no website`.

## Local data

Your records are saved in `data/businesses.local.csv`. That file is listed in `.gitignore` so it should stay local. Do not upload it or add private contact details.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

