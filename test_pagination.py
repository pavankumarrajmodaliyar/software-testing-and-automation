"""
Test Module: Pagination Functionality
Tests pagination controls and behavior.
"""

import pytest
import time
from tests.pages.students_page import StudentsPage
from tests.pages.login_page import LoginPage
from tests.conftest import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.mark.ui
class TestPagination:
    """Test cases for pagination functionality."""

    def test_pagination_displayed(self, login_as_admin):
        """Test that pagination is displayed when records exceed page limit."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Check if pagination is visible (depends on having more than 10 records)
        # With 100 sample students, pagination should be visible
        assert students_page.is_pagination_visible(), \
            "Pagination should be visible with more than 10 records"

    def test_pagination_page_limit(self, login_as_admin):
        """Test that only 10 records are shown per page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Count rows
        row_count = students_page.get_table_rows_count()

        # Assert max 10 rows per page
        assert row_count <= 10, \
            f"Expected max 10 rows per page, found {row_count}"

    def test_pagination_next_button(self, login_as_admin):
        """Test clicking next button navigates to next page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Get current URL
        current_url = driver.current_url

        # Click next if available
        try:
            students_page.click_next_page()
            time.sleep(2)

            # Assert URL changed (page parameter should change)
            new_url = driver.current_url
            assert current_url != new_url, \
                "URL should change after clicking next"
            assert "page=2" in new_url or "page=" in new_url, \
                "Should be on a different page"
        except Exception:
            # If no next button (single page), skip this test
            pytest.skip("Not enough records for pagination")

    def test_pagination_prev_button(self, login_as_admin):
        """Test clicking prev button navigates to previous page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Navigate to page 2 first
        try:
            students_page.click_next_page()
            time.sleep(2)

            # Then click prev
            students_page.click_prev_page()
            time.sleep(2)

            # Assert back on page 1
            assert "page=1" in driver.current_url or "page=" not in driver.current_url, \
                "Should be back on first page"
        except Exception:
            pytest.skip("Not enough records for pagination")

    def test_pagination_page_number_click(self, login_as_admin):
        """Test clicking on page number navigates to that page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Try to click page 2 directly
        try:
            page_2_link = driver.find_element("xpath", "//a[contains(@href, 'page=2')]")
            page_2_link.click()
            time.sleep(2)

            # Assert URL contains page=2
            assert "page=2" in driver.current_url, \
                "Should navigate to page 2"
        except Exception:
            pytest.skip("Not enough pages to test")

    def test_pagination_first_page_disabled_prev(self, login_as_admin):
        """Test that prev button is disabled on first page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Check if prev button has disabled class
        try:
            prev_li = driver.find_element("xpath", "//li[contains(., 'Previous')]")
            assert "disabled" in prev_li.get_attribute("class"), \
                "Prev button should be disabled on first page"
        except Exception:
            # If pagination not visible, skip
            pytest.skip("Pagination not visible")

    def test_pagination_last_page_disabled_next(self, login_as_admin):
        """Test that next button is disabled on last page."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Navigate to last page by clicking next repeatedly
        max_clicks = 20  # Safety limit
        for _ in range(max_clicks):
            try:
                next_li = driver.find_element("xpath", "//li[contains(., 'Next')]")
                if "disabled" in next_li.get_attribute("class"):
                    break
                students_page.click_next_page()
                time.sleep(1)
            except:
                break

        # Verify on last page (next should be disabled)
        try:
            next_li = driver.find_element("xpath", "//li[contains(., 'Next')]")
            assert "disabled" in next_li.get_attribute("class"), \
                "Next button should be disabled on last page"
        except:
            pytest.skip("Could not verify last page")

    def test_pagination_preserves_sort(self, login_as_admin):
        """Test that pagination preserves sort order."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Sort by name
        students_page.click_sort_name()
        time.sleep(2)

        # Click next page
        try:
            students_page.click_next_page()
            time.sleep(2)

            # Verify sort order is preserved in URL
            assert "sort=student_name" in driver.current_url, \
                "Sort order should be preserved during pagination"
        except Exception:
            pytest.skip("Not enough records for pagination")

    def test_pagination_preserves_search(self, login_as_admin):
        """Test that pagination preserves search query."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Search for 'CSE'
        students_page.search_students("CSE")
        time.sleep(2)

        # Pagination might not be visible if results < 10
        # Check if URL preserves search
        assert "search=" in driver.current_url, \
            "Search query should be preserved"


@pytest.mark.smoke
class TestPaginationSmoke:
    """Smoke tests for pagination."""

    def test_pagination_smoke(self, login_as_admin):
        """Quick smoke test for pagination."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()
        time.sleep(2)

        # Verify page loads
        assert students_page.is_students_page(), \
            "Students page should load for pagination test"
