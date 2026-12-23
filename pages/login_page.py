from config.settings import BASE_URL
from pages.base_page import BasePage, data_test


class LoginPage(BasePage):
    USERNAME = data_test("username")
    PASSWORD = data_test("password")
    LOGIN = data_test("login-button")
    ERROR = data_test("error")

    def open(self):
        self.driver.get(BASE_URL)
        return self

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN)

    def error_message(self):
        return self.text_of(self.ERROR)
