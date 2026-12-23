# SauceDemo UI Automation
Python, Selenium, pytest, Page Object Model. Requires Python 3.10+ and Google Chrome.

## Setup
    python -m venv .venv
    .venv\Scripts\activate        # Windows
    source .venv/bin/activate     # Mac/Linux
    pip install -r requirements.txt

## Run
    pytest                  # visible browser
    pytest --headless
    pytest tests/test_checkout.py

Report: `reports/report.html` (failed UI tests include a screenshot).

## Structure
- `pages/` page objects, with shared waits in `base_page.py`
- `tests/` test cases
- `config/` URL, timeout, password (override with environment variables)
- `data/` test data
- `conftest.py` fixtures, headless option, screenshot hook
