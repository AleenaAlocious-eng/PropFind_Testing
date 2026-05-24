# conftest.py
# Runs automatically before and after every test.
# Opens browser before test, closes after test.
# Do NOT modify this file.

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    # SETUP — runs before each test
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)

    yield driver  # gives browser to the test

    # TEARDOWN — runs after each test
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """
    Use this when your test needs
    to start already logged in
    """
    from pages.login_page import LoginPage
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    return driver# -*- coding: utf-8 -*-

