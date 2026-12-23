from pages.base_page import BasePage, data_test


class CheckoutPage(BasePage):
    FIRST = data_test("firstName")
    LAST = data_test("lastName")
    ZIP = data_test("postalCode")
    CONTINUE = data_test("continue")
    PRICES = data_test("inventory-item-price")
    SUBTOTAL = data_test("subtotal-label")
    FINISH = data_test("finish")
    COMPLETE = data_test("complete-header")

    def enter_details(self, first_name, last_name, postal_code):
        self.type(self.FIRST, first_name)
        self.type(self.LAST, last_name)
        self.type(self.ZIP, postal_code)
        self.click(self.CONTINUE)

    def subtotal(self):
        return float(self.text_of(self.SUBTOTAL).split("$")[1])

    def item_total(self):
        return sum(float(e.text.replace("$", "")) for e in self.find_all(self.PRICES))

    def finish(self):
        self.click(self.FINISH)

    def confirmation(self):
        return self.text_of(self.COMPLETE)
