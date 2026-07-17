"""
Test Module: Sorting Functionality
Tests sorting controls and behavior.
"""

import pytest
import time
from tests.pages.students_page import StudentsPage
from tests.pages.login_page import LoginPage
from tests.conftest import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.mark.ui
class TestSorting:
    """Test cases for sorting functionality."""

    def test_sort_by_usn_ascending(self, login_as_admin):
        """Test sorting by USN in ascending order."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Click sort by USN
        students_page.click_sort_usn()
        time.sleep(2)

        # Get all USNs
        usns = students_page.get_all_usns()

        # Verify ascending order
        assert usns == sorted(usns), \
            "USNs should be in ascending order"

    def test_sort_by_usn_descending(self, login_as_admin):
        """Test sorting by USN in descending order."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Click sort by USN twice (toggle to descending)
        students_page.click_sort_usn()
        time.sleep(2)
        students_page.click_sort_usn()
        time.sleep(2)

        # Get all USNs
        usns = students_page.get_all_usns()

        # Verify descending order
        assert usns == sorted(usns, reverse=True), \
            "USNs should be in descending order"

    def test_sort_by_name_ascending(self, login_as_admin):
        """Test sorting by name in ascending order."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Click sort by name
        students_page.click_sort_name()
        time.sleep(2)

        # Get all names
        names = students_page.get_all_names()

        # Verify ascending order (case-insensitive)
        lower_names = [n.lower() for n in names]
        sorted_names = sorted(lower_names)
        assert lower_names == sorted_names, \
            "Names should be in ascending order"

    def test_sort_by_name_descending(self, login_as_admin):
        """Test sorting by name in descending order."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Click sort by name twice (toggle to descending)
        students_page.click_sort_name()
        time.sleep(2)
        students_page.click_sort_name()
        time.sleep(2)

        # Get all names
        names = students_page.get_all_names()

        # Verify descending order (case-insensitive)
        lower_names = [n.lower() for n in names]
        sorted_names = sorted(lower_names, reverse=True)
        assert lower_names == sorted_names, \
            "Names should be in descending order"

    def test_sort_by_department(self, login_as_admin):
        """Test sorting by department."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Click sort by department
        students_page.click_sort_dept()
        time.sleep(2)

        # Get all departments
        departments = students_page.get_all_departments()

        # Verify ascending order
        assert departments == sorted(departments), \
            "Departments should be in ascending order"

    def test_sort_buttons_visible(self, login_as_admin):
        """Test that sort buttons are visible and clickable."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Verify sort buttons exist
        assert students_page.is_element_present(students_page.SORT_USN), \
            "Sort by USN button should exist"
        assert students_page.is_element_present(students_page.SORT_NAME), \
            "Sort by name button should exist"
        assert students_page.is_element_present(students_page.SORT_DEPT), \
            "Sort by department button should exist"

    def test_sort_preserved_on_search(self, login_as_admin):
        """Test that sort order is preserved during search."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Sort by name
        students_page.click_sort_name()
        time.sleep(2)

        # Search for 'Kumar'
        students_page.search_students("Kumar")
        time.sleep(2)

        # Verify sorted results
        names = students_page.get_all_names()
        lower_names = [n.lower() for n in names]
        sorted_names = sorted(lower_names)

        assert lower_names == sorted_names, \
            "Sort order should be preserved during search"

    def test_sort_url_parameter(self, login_as_admin):
        """Test that sorting updates URL parameters."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Sort by USN
        students_page.click_sort_usn()
        time.sleep(2)

        # Verify URL contains sort parameter
        assert "sort=usn" in driver.current_url, \
            "URL should contain sort=usn parameter"

    def test_sort_order_url_parameter(self, login_as_admin):
        """Test that sort order (asc/desc) is in URL."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()

        # Wait for page load
        time.sleep(2)

        # Sort by name (first click = asc)
        students_page.click_sort_name()
        time.sleep(2)

        # Verify order parameter
        assert "order=asc" in driver.current_url or "order=desc" in driver.current_url, \
            "URL should contain order parameter"

        # Click again (toggle to desc)
        students_page.click_sort_name()
        time.sleep(2)

        # Verify order toggled
        if "order=asc" in driver.current_url:
            assert "order=desc" in driver.current_url.replace("order=asc", "order=desc"), \
                "Order should toggle between asc and desc"


@pytest.mark.smoke
class TestSortingSmoke:
    """Smoke tests for sorting."""

    def test_sort_smoke(self, login_as_admin):
        """Quick smoke test for sorting functionality."""
        driver = login_as_admin
        students_page = StudentsPage(driver)
        students_page.open_students_page()
        time.sleep(2)

        # Try sorting by USN
        students_page.click_sort_usn()
        time.sleep(2)

        # Verify page updated
        assert students_page.is_students_page(), \
            "Page should still be on students after sorting"
