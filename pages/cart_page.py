# cart_page.py
# This is the cart page — saved properties.

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):

    # ─────────────────────────────────────────
    # LOCATORS
    # ─────────────────────────────────────────
    PAGE_TITLE     = (By.CLASS_NAME, "title")
    CART_ITEMS     = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES     = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES    = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS = (By.XPATH, "//button[text()='Remove']")
    CONTINUE_BTN   = (By.ID, "continue-shopping")
    CHECKOUT_BTN   = (By.ID, "checkout")

    # ─────────────────────────────────────────
    # ACTIONS
    # ─────────────────────────────────────────

    def get_page_title(self):
        """Get page heading"""
        return self.get_text(self.PAGE_TITLE)

    def get_number_of_items(self):
        """Count items in cart"""
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_item_names(self):
        """Get names of all items in cart"""
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [e.text for e in elements]

    def remove_first_item(self):
        """Click Remove on first item"""
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        if buttons:
            buttons[0].click()

    def click_continue_shopping(self):
        """Go back to listings"""
        self.click(self.CONTINUE_BTN)

    def click_checkout(self):
        """Go to checkout"""
        self.click(self.CHECKOUT_BTN)# -*- coding: utf-8 -*-

