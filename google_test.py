from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_open_google():
    # Launch Chrome browser
    driver = webdriver.Chrome()

    # Open Google
    driver.get("https://www.google.com")

    # Maximize the browser
    driver.maximize_window()

    # Verify the page title contains "Google"
    assert "Google" in driver.title

    # Wait for 5 minutes (300 seconds)
    time.sleep(3)

    # Close the browser
    driver.quit()