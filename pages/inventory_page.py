# inventory_page.py
# This is the property listings page.
# After login the user lands here.

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class InventoryPage(BasePage):

    # ─────────────────────────────────────────
    # LOCATORS
    # ─────────────────────────────────────────
    PAGE_TITLE       = (By.CLASS_NAME, "title")
    SORT_DROPDOWN    = (By.CLASS_NAME, "product_sort_container")
    PROPERTY_CARDS   = (By.CLASS_NAME, "inventory_item")
    PROPERTY_NAMES   = (By.CLASS_NAME, "inventory_item_name")
    PROPERTY_PRICES  = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BTNS = (By.XPATH, "//button[text()='Add to cart']")
    CART_ICON        = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE       = (By.CLASS_NAME, "shopping_cart_badge")
    BURGER_MENU      = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK      = (By.ID, "logout_sidebar_link")

    # ─────────────────────────────────────────
    # ACTIONS
    # ─────────────────────────────────────────

    def get_page_title(self):
        """Get the page heading"""
        return self.get_text(self.PAGE_TITLE)

    def get_all_property_names(self):
        """Get list of all item names on page"""
        elements = self.driver.find_elements(*self.PROPERTY_NAMES)
        return [e.text for e in elements]

    def get_all_prices(self):
        """Get all prices as numbers without $ sign"""
        elements = self.driver.find_elements(*self.PROPERTY_PRICES)
        return [float(e.text.replace("$", "")) for e in elements]

    def get_number_of_listings(self):
        """Count how many items are displayed"""
        return len(self.driver.find_elements(*self.PROPERTY_CARDS))

    def sort_by(self, option):
        """Sort the listings
        'az'   = Name A to Z
        'za'   = Name Z to A
        'lohi' = Price low to high
        'hilo' = Price high to low
        """
        dropdown = self.find_element(self.SORT_DROPDOWN)
        select = Select(dropdown)
        select.select_by_value(option)

    def add_first_item_to_cart(self):
        """Click Add to cart on first listing"""
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BTNS)
        buttons[0].click()

    def get_cart_count(self):
        """Get the number shown on cart icon"""
        try:
            return self.get_text(self.CART_BADGE)
        except:
            return "0"

    def click_cart(self):
        """Click the cart icon"""
        self.click(self.CART_ICON)

    def logout(self):
        """Open menu and click logout"""
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)# -*- coding: utf-8 -*-

