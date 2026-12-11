from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.user_feed_page import UserFeedPage


class LoginPage(BasePage):
    URL = "https://findmate.masterschool.com/auth"

    # Locators
    EMAIL = (By.ID, "form4")
    PASSWORD = (By.ID, "form5")
    LOGIN_BTN = (By.XPATH, "//button[@role='button' and text() = 'Login']")

    def load(self):
        self.open(self.URL)
        return self

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        return UserFeedPage(self.driver)