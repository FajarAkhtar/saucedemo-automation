import pytest

from config.settings import PASSWORD
from pages.products_page import ProductsPage


def test_valid_login(login_page, data):
    login_page.login(data["users"]["standard"], PASSWORD)
    assert ProductsPage(login_page.driver).title() == "Products"


@pytest.mark.parametrize("user, password, error", [
    ("locked", PASSWORD, "locked out"),
    ("standard", "wrong_password", "do not match"),
])
def test_invalid_login(login_page, data, user, password, error):
    login_page.login(data["users"][user], password)
    assert error in login_page.error_message()
