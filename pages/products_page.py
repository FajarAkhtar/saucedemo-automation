from pages.base_page import BasePage, data_test


class ProductsPage(BasePage):
    TITLE = data_test("title")
    SORT = data_test("product-sort-container")
    NAMES = data_test("inventory-item-name")
    PRICES = data_test("inventory-item-price")
    BADGE = data_test("shopping-cart-badge")
    CART = data_test("shopping-cart-link")

    def title(self):
        return self.text_of(self.TITLE)

    def sort_by(self, value):
        self.select(self.SORT, value)

    def names(self):
        return [e.text for e in self.find_all(self.NAMES)]

    def prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self.PRICES)]

    def add(self, product):
        self.click(data_test(f"add-to-cart-{product}"))

    def remove(self, product):
        self.click(data_test(f"remove-{product}"))

    def cart_count(self):
        return int(self.text_of(self.BADGE))

    def cart_is_empty(self):
        return self.is_absent(self.BADGE)

    def open_cart(self):
        self.click(self.CART)
