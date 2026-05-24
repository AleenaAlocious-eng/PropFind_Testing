# test_inventory.py
# TC101 to TC103 written by developer
# TC104 and TC105 are YOUR tasks

import pytest
from pages.inventory_page import InventoryPage

class TestInventory:

    def test_TC101_listings_page_loads(self, logged_in_driver):
        """Page title is Products and 6 items visible"""
        inventory = InventoryPage(logged_in_driver)

        title = inventory.get_page_title()
        assert title == "Products", \
            f"Expected Products. Got: {title}"

        count = inventory.get_number_of_listings()
        assert count == 6, \
            f"Expected 6 listings. Got: {count}"

    def test_TC102_sort_price_low_to_high(self, logged_in_driver):
        """Prices in ascending order after sorting"""
        inventory = InventoryPage(logged_in_driver)
        inventory.sort_by("lohi")

        prices = inventory.get_all_prices()
        assert prices == sorted(prices), \
            f"Prices not ascending: {prices}"

    def test_TC103_add_item_to_cart(self, logged_in_driver):
        """Cart badge shows 1 after adding item"""
        inventory = InventoryPage(logged_in_driver)
        inventory.add_first_item_to_cart()

        count = inventory.get_cart_count()
        assert count == "1", \
            f"Expected 1. Got: {count}"

    # ── TC_104 — YOUR TASK ─────────────────────────────────
    # Test sort by name Z to A
    # Steps:
    # 1. inventory = InventoryPage(logged_in_driver)
    # 2. inventory.sort_by("za")
    # 3. names = inventory.get_all_property_names()
    # 4. assert names == sorted(names, reverse=True)
    def test_TC104_sort_name_z_to_a(self, logged_in_driver):
        pass  # DELETE this and write your code

    # ── TC_105 — YOUR TASK ─────────────────────────────────
    # Test sort by price high to low
    # Steps:
    # 1. inventory = InventoryPage(logged_in_driver)
    # 2. inventory.sort_by("hilo")
    # 3. prices = inventory.get_all_prices()
    # 4. assert prices == sorted(prices, reverse=True)
    def test_TC105_sort_price_high_to_low(self, logged_in_driver):
        pass  # DELETE this and write your code# -*- coding: utf-8 -*-

