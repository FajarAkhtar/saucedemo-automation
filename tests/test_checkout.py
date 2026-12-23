from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_end_to_end_checkout(products_page, data):
    for product in data["products"]:
        products_page.add(product)
    products_page.open_cart()

    cart = CartPage(products_page.driver)
    assert len(cart.item_names()) == len(data["products"])
    cart.checkout()

    checkout = CheckoutPage(products_page.driver)
    checkout.enter_details(**data["customer"])
    assert checkout.subtotal() == round(checkout.item_total(), 2)
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"
