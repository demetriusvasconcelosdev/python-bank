# Sistema Bancário com API

Simulate individual and business accounts with atomic balance changes in cents.

## Run locally

Use Python 3.12 in a virtual environment. Run `pip install -r requirements.txt`, `python check.py` and `flask --app app run`.

Local learning service. See [check.py](check.py) for sample requests. This simulation uses a sample withdrawal limit of 500 BRL for individuals. It has no authentication or real financial integration.

## Project structure

The service package separates accounts rules from the web entry point. Database initialization is isolated in service/database.py.

## Verification

Run `python check.py` using the dependencies in requirements.txt.
