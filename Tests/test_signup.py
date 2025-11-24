import json
import os
import pytest
from selenium import webdriver
from Pages.signup import FormPage

# Load test data from JSON
with open("Resources/data.json", "r") as f:
    test_data = json.load(f)

with open("config.properties") as f:
    config = dict(line.strip().split("=", 1) for line in f if "=" in line)

@pytest.mark.parametrize("entry", test_data)
def test_form_submission(driver, entry):

    form = FormPage(driver)

    try:
        form.open(config["url"])
        form.fill_personal_details(
            entry["first_name"],
            entry["last_name"],
            entry["email"],
            entry["gender"],
            entry["phone"]
        )
        form.select_subjects(entry["subject"])
        form.select_hobbies(entry["hobbies"])
        form.upload_file(entry["file_path"])
        form.submit_form()

        confirmation = form.validate_confirmation()
        assert "Thanks for submitting the form" in confirmation
        os.makedirs("screenshots", exist_ok=True)
        screenshot_path = f"screenshots/{entry['first_name']}_{entry['last_name']}_confirmation.png"
        form.capture_screenshot(screenshot_path)

    finally:
        driver.quit()