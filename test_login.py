"""
Test Module: Login Functionality
Tests login page and authentication flow.
"""

import pytest
import time
from tests.pages.login_page import LoginPage
from tests.pages.dashboard_page import DashboardPage
from tests.conftest import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD, STUDENT_USERNAME, STUDENT_PASSWORD


@pytest.mark.ui
class TestLogin:
    """Test cases for login functionality."""

    def test_login_page_elements(self, driver):
        """Test that all login page elements are displayed correctly."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Assert page loaded
        assert login_page.is_login_page(), "Should be on login page"

        # Assert elements are visible
        assert login_page.is_username_field_displayed(), "Username field should be visible"
        assert login_page.is_password_field_displayed(), "Password field should be visible"
        assert login_page.is_login_button_displayed(), "Login button should be visible"

    def test_admin_login_success(self, driver):
        """Test successful admin login redirects to dashboard."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Perform login as admin
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)

        # Wait for redirect
        time.sleep(2)

        # Assert redirected to dashboard
        assert "dashboard" in driver.current_url.lower(), \
            "Admin login should redirect to dashboard"

    def test_student_login_success(self, driver):
        """Test successful student login redirects to dashboard."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Perform login as student
        login_page.login(STUDENT_USERNAME, STUDENT_PASSWORD)

        # Wait for redirect
        time.sleep(2)

        # Assert redirected to dashboard
        assert "dashboard" in driver.current_url.lower(), \
            "Student login should redirect to dashboard"

    def test_login_invalid_credentials(self, driver):
        """Test login with invalid credentials shows error message."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Attempt login with invalid credentials
        login_page.login("invalid_user", "invalid_password")

        # Wait for error response
        time.sleep(1)

        # Assert error message is displayed
        error_msg = login_page.get_error_message()
        assert error_msg is not None, "Error message should be displayed"
        assert "invalid" in error_msg.lower(), \
            "Error message should mention invalid credentials"

    def test_login_empty_fields(self, driver):
        """Test login with empty fields."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Attempt login with empty fields (HTML5 validation should prevent)
        login_page.enter_username("")
        login_page.enter_password("")
        login_page.click_login_button()

        # Should stay on login page
        assert login_page.is_login_page(), \
            "Should remain on login page with empty fields"

    def test_login_empty_password(self, driver):
        """Test login with valid username but empty password."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Enter username only
        login_page.enter_username(ADMIN_USERNAME)
        login_page.enter_password("")
        login_page.click_login_button()

        # Should stay on login page due to HTML5 validation
        assert login_page.is_login_page(), \
            "Should remain on login page with empty password"

    def test_logout_redirects_to_login(self, login_as_admin):
        """Test that logout redirects to login page."""
        driver = login_as_admin

        # Navigate to dashboard
        dashboard_page = DashboardPage(driver)

        # Click logout
        dashboard_page.click_logout()

        # Wait for redirect
        time.sleep(1)

        # Assert redirected to login page
        assert "login" in driver.current_url.lower(), \
            "Logout should redirect to login page"

    def test_login_page_title(self, driver):
        """Test login page has correct title."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        # Assert page title
        title = login_page.get_title()
        assert "Login" in title or "Student Management" in title, \
            "Page title should contain 'Login' or 'Student Management'"


@pytest.mark.smoke
class TestLoginSmoke:
    """Smoke tests for login functionality."""

    def test_login_smoke(self, driver):
        """Quick smoke test for login functionality."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        assert "dashboard" in driver.current_url.lower(), \
            "Login smoke test should pass"
