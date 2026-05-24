# login_page.py
# Handles everything on the login page.
# If test fails with NoSuchElementException
# inspect the website and update the LOCATORS section.

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    # ─────────────────────────────────────────
    # LOCATORS
    # These are the HTML identifiers for each
    # element on the login page
    # ─────────────────────────────────────────
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CLASS_NAME, "error-message-container")
    ERROR_TEXT     = (By.XPATH, "//h3[@data-test='error']")

    # ─────────────────────────────────────────
    # URL
    # ─────────────────────────────────────────
    URL = "https://www.saucedemo.com"

    # ─────────────────────────────────────────
    # ACTIONS
    # These are things you can DO on this page
    # ─────────────────────────────────────────

    def open(self):
        """Open the login page in browser"""
        self.driver.get(self.URL)

    def enter_username(self, username):
        """Type into the username field"""
        self.type_text(self.USERNAME_FIELD, username)

    def enter_password(self, password):
        """Type into the password field"""
        self.type_text(self.PASSWORD_FIELD, password)

    def click_login(self):
        """Click the Login button"""
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Do full login in one step"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        """Read the error message text"""
        return self.get_text(self.ERROR_TEXT)

    def is_error_displayed(self):
        """Check if error message is visible"""
        return self.is_displayed(self.ERROR_MESSAGE)# -*- coding: utf-8 -*-

