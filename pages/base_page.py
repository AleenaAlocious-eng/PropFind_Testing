# base_page.py
# This is the foundation of the framework.
# Every page class uses this.
# Do NOT modify this file.

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Wait for element to be visible and return it"""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        """Wait for element to be clickable then click"""
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def type_text(self, locator, text):
        """Clear field and type text"""
        field = self.find_element(locator)
        field.clear()
        field.send_keys(text)

    def get_text(self, locator):
        """Get visible text of element"""
        return self.find_element(locator).text

    def is_displayed(self, locator):
        """Check if element is visible on page"""
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False

    def get_current_url(self):
        """Get current page URL"""
        return self.driver.current_url

    def take_screenshot(self, name):
        """Take screenshot and save to screenshots folder"""
        os.makedirs("screenshots", exist_ok=True)
        self.driver.save_screenshot(f"screenshots/{name}.png")
        print(f"Screenshot saved: screenshots/{name}.png")# -*- coding: utf-8 -*-

