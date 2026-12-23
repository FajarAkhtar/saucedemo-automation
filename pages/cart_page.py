from pages.base_page import BasePage, data_test


class CartPage(BasePage):
    NAMES = data_test("inventory-item-name")
    CHECKOUT = data_test("checkout")

    def item_names(self):
        return [e.text for e in self.find_all(self.NAMES)]

    def checkout(self):
        self.click(self.CHECKOUT)
