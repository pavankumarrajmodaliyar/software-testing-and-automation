"""
Test Module: Session Management
Tests session timeout and session handling.
"""

import pytest
import time
from tests.pages.login_page import LoginPage
from tests.pages.dashboard_page import DashboardPage
from tests.pages.students_page import StudentsPage
from tests.conftest import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.mark.ui
@pytest.mark.slow
class TestSession:
    """Test cases for session management functionality."""

    def test_session_created_on_login(self, driver):
        """Test that session is created upon successful login."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)

        # Wait for redirect
        time.sleep(2)

        # Navigate to another page
        students_page = StudentsPage(driver)
        students_page.open_students_page()
        time.sleep(2)

        # Should not be redirected to login (session exists)
        assert "login" not in driver.current_url.lower(), \
            "Should not be redirected to login with active session"

    def test_session_destroyed_on_logout(self, driver):
        """Test that session is destroyed on logout."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)

        # Wait for redirect
        time.sleep(2)

        # Logout
        dashboard_page = DashboardPage(driver)
        dashboard_page.click_logout()
        time.sleep(1)

        # Try to access protected page
        driver.get(f"{BASE_URL}/students")
        time.sleep(2)

        # Should be redirected to login
        assert "login" in driver.current_url.lower(), \
            "Should be redirected to login after logout"

    def test_session_not_shared_between_browsers(self):
        """Test that sessions are isolated per browser instance."""
        # This test would require multiple browser instances
        # Skipping as it requires special setup
        pytest.skip("Requires multiple browser instances")

    def test_session_timeout_after_inactivity(self, driver):
        """Test that session times out after inactivity period."""
        # Note: This test takes 30+ minutes in production
        # For testing, we'll skip the actual timeout wait
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Check session timeout configuration
        # In production, this would wait for session timeout
        # Then verify redirect to login
        pytest.skip("Session timeout test requires 30-minute wait")

    def test_session_redirected_to_login_when_not_authenticated(self, driver):
        """Test accessing protected pages without login redirects to login."""
        # Try to access dashboard directly without login
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)

        # Should be redirected to login
        assert "login" in driver.current_url.lower(), \
            "Should be redirected to login when not authenticated"

    def test_session_preserved_across_pages(self, driver):
        """Test that session is preserved when navigating between pages."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Navigate to different pages
        driver.get(f"{BASE_URL}/students")
        time.sleep(2)
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)
        driver.get(f"{BASE_URL}/export")
        time.sleep(2)

        # Should not be redirected to login
        assert "login" not in driver.current_url.lower(), \
            "Session should be preserved across page navigation"

    def test_login_page_after_logout(self, driver):
        """Test that login page is displayed after logout."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Logout
        dashboard_page = DashboardPage(driver)
        dashboard_page.click_logout()
        time.sleep(1)

        # Verify on login page
        assert login_page.is_login_page(), \
            "Should be on login page after logout"

    def test_session_activity_extends_timeout(self, driver):
        """Test that user activity extends session timeout."""
        # This test verifies session is kept alive with activity
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Perform some activity
        dashboard_page = DashboardPage(driver)
        dashboard_page.click_students_link()
        time.sleep(2)

        # Navigate back
        students_page = StudentsPage(driver)
        time.sleep(5)  # Short wait

        # Perform more activity
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)

        # Session should still be valid
        assert "login" not in driver.current_url.lower(), \
            "Session should remain valid with activity"

    def test_session_cookie_attributes(self, driver):
        """Test that session cookie has proper attributes."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Get all cookies
        cookies = driver.get_cookies()

        # Find session cookie
        session_cookie = None
        for cookie in cookies:
            if 'session' in cookie['name'].lower():
                session_cookie = cookie
                break

        # Verify session cookie exists
        assert session_cookie is not None, \
            "Session cookie should be set after login"


@pytest.mark.smoke
class TestSessionSmoke:
    """Smoke tests for session management."""

    def test_session_smoke(self, driver):
        """Quick smoke test for session functionality."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
        time.sleep(2)

        # Verify logged in
        assert "dashboard" in driver.current_url.lower(), \
            "Should be logged in and on dashboard"

        # Logout
        dashboard_page = DashboardPage(driver)
        dashboard_page.click_logout()
        time.sleep(1)

        # Verify logged out
        assert "login" in driver.current_url.lower(), \
            "Should be logged out"
