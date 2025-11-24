import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.options import Options as EdgeOptions
import os

# Read config.properties
def read_config():
    config = {}
    with open("config.properties") as f:
        for line in f:
            if "=" in line:
                key, value = line.strip().split("=", 1)
                config[key] = value
    return config

@pytest.fixture
def driver():
    config = read_config()
    browser = config.get("browser", "chrome").lower()

    if browser == "chrome":
        options = Options()
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        #options.add_argument("--incognito")
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        })
        driver = webdriver.Chrome(options=options)

    elif browser == "edge":
        options = EdgeOptions()
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-notifications")
        driver = webdriver.Edge(options=options)
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        print(f"Warning: Unsupported browser '{browser}', using default Chrome WebDriver.")
        driver = webdriver.Chrome()

    driver.maximize_window()
    yield driver
    driver.quit()
