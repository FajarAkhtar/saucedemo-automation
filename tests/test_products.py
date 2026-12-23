import pytest


@pytest.mark.parametrize("option, attribute, reverse", [
    ("az", "names", False),
    ("za", "names", True),
    ("lohi", "prices", False),
    ("hilo", "prices", True),
])
def test_sorting(products_page, option, attribute, reverse):
    products_page.sort_by(option)
    values = getattr(products_page, attribute)()
    assert values == sorted(values, reverse=reverse)
