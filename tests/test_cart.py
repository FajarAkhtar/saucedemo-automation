def test_add_and_remove(products_page, data):
    first, second = data["products"]
    products_page.add(first)
    products_page.add(second)
    assert products_page.cart_count() == 2

    products_page.remove(first)
    assert products_page.cart_count() == 1

    products_page.remove(second)
    assert products_page.cart_is_empty()
