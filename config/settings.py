import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
# Public demo password shown on the login page
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
