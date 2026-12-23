# AI usage
Tool: Claude. Used to generate the Part 2 framework.

## Prompt
Build a test automation framework for https://www.saucedemo.com using
Python, Selenium and pytest with the Page Object Model.

Cover: valid login, locked-out and wrong-password login, product
sorting, add/remove from cart, and end-to-end checkout.

Include: a base page with explicit waits (no time.sleep), stable
data-test locators, config and test data in separate files, pytest
fixtures for the driver, headless option, meaningful assertions,
pytest-html report, screenshots on failure, requirements.txt,
.gitignore and README.

Create the files, and explain the key design decisions so I can
present them in a demo.
