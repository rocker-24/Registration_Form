from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FormPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def fill_personal_details(self, first_name, last_name, email, gender, phone):
        self.driver.find_element(By.ID, "firstName").send_keys(first_name)
        self.driver.find_element(By.ID, "lastName").send_keys(last_name)
        self.driver.find_element(By.ID, "userEmail").send_keys(email)
        self.driver.find_element(By.XPATH, f"//label[text()='{gender}']").click()
        self.driver.find_element(By.ID, "userNumber").send_keys(phone)

    def upload_file(self, file_path):
        self.driver.find_element(By.ID, "uploadPicture").send_keys(file_path)

    def select_subjects(self, subject):
        subject_input = self.driver.find_element(By.ID, "subjectsInput")
        subject_input.send_keys(subject)
        subject_input.send_keys("\n")

    def select_hobbies(self, hobbies):
        for hobby in hobbies:
            hobby_element = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, f"//label[text()='{hobby}']"))
            )
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", hobby_element)
            # Click using ActionChains to avoid interception
            ActionChains(self.driver).move_to_element(hobby_element).click().perform()

    def submit_form(self):
        self.driver.find_element(By.ID, "submit").click()

    def validate_confirmation(self):
        modal = self.wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg")))
        return modal.text

    def capture_screenshot(self, filename):
        self.driver.save_screenshot(filename)