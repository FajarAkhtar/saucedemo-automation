import json
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver

from config.settings import PASSWORD
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome headless")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1366,900")
    # Stop Chrome's password popups from blocking the page
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture(scope="session")
def data():
    return json.loads((Path(__file__).parent / "data" / "test_data.json").read_text())


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def products_page(login_page, data):
    login_page.login(data["users"]["standard"], PASSWORD)
    return ProductsPage(login_page.driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if report.when in ("setup", "call") and report.failed and driver:
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
        report.extras = extras
