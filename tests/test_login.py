import pytest
from pages.login_page import LoginPage


class TestLogin:

    def test_TC001_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        assert "inventory" in driver.current_url, f"Expected inventory page. Got: {driver.current_url}"

    def test_TC002_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_error_displayed(), "Error should show for locked user"
        error = login_page.get_error_message()
        assert "locked out" in error.lower(), f"Expected locked out in error. Got: {error}"

    def test_TC003_wrong_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "wrongpassword")
        assert login_page.is_error_displayed(), "Error should show for wrong password"

    def test_TC004_empty_username(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("", "secret_sauce")
        assert login_page.is_error_displayed(), "Error should show for empty username"
        error = login_page.get_error_message()
        assert "Username is required" in error, f"Expected Username is required. Got: {error}"

    def test_TC005_empty_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "")
        assert login_page.is_error_displayed(), "Error should show for empty password"
        error = login_page.get_error_message()
        assert "Password is required" in error, f"Expected Password is required. Got: {error}"

    def test_TC006_both_fields_empty(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("", "")
        assert login_page.is_error_displayed(), "Error should show for empty username"
        error = login_page.get_error_message()
        assert "Username is required" in error, f"Expected Username is required. Got: {error}"

        