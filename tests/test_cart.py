# test_cart.py
# TC201 and TC202 written by developer
# TC203 is YOUR task

import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

class TestCart:

    def test_TC201_cart_page_loads(self, logged_in_driver):
        """Cart page title shows Your Cart"""
        inventory = InventoryPage(logged_in_driver)
        inventory.click_cart()

        cart = CartPage(logged_in_driver)
        title = cart.get_page_title()
        assert title == "Your Cart", \
            f"Expected Your Cart. Got: {title}"

    def test_TC202_item_appears_in_cart(self, logged_in_driver):
        """After adding item it appears in cart"""
        inventory = InventoryPage(logged_in_driver)
        inventory.add_first_item_to_cart()
        inventory.click_cart()

        cart = CartPage(logged_in_driver)
        assert cart.get_number_of_items() == 1, \
            "Expected 1 item in cart"

    # ── TC_203 — YOUR TASK ─────────────────────────────────
    # Test remove item from cart
    # Steps:
    # 1. inventory = InventoryPage(logged_in_driver)
    # 2. inventory.add_first_item_to_cart()
    # 3. inventory.click_cart()
    # 4. cart = CartPage(logged_in_driver)
    # 5. assert cart.get_number_of_items() == 1
    # 6. cart.remove_first_item()
    # 7. assert cart.get_number_of_items() == 0
    def test_TC203_remove_item_from_cart(self, logged_in_driver):
        pass  # DELETE this and write your code# -*- coding: utf-8 -*-

