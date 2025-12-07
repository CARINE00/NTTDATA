from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from datetime import datetime
import os



class PracticeFormPage:
    URL = "https://demoqa.com/automation-practice-form"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.driver.maximize_window()
        # remover anuncios que atrapalham clique
        self.driver.execute_script("document.getElementById('fixedban')?.remove();")
        self.driver.execute_script("document.querySelector('footer')?.remove();")

    def fill_first_name(self, value):
        self.driver.find_element(By.ID, "firstName").send_keys(value)

    def fill_last_name(self, value):
        self.driver.find_element(By.ID, "lastName").send_keys(value)

    def fill_email(self, value):
        self.driver.find_element(By.ID, "userEmail").send_keys(value)

    def select_gender_male(self):
        self.driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

    def fill_mobile(self, value):
        self.driver.find_element(By.ID, "userNumber").send_keys(value)

    def select_birth_date(self, day, month, year):
       # abre o datepicker
        self.driver.find_element(By.ID, "dateOfBirthInput").click()

        # seleciona o ano
        year_select = Select(self.driver.find_element(By.CLASS_NAME, "react-datepicker__year-select"))
        year_select.select_by_visible_text(year)

        # seleciona o mês 
        month_select = Select(self.driver.find_element(By.CLASS_NAME, "react-datepicker__month-select"))
        month_select.select_by_visible_text(month)

        # seleciona o dia (no calendário aparece sem zero à esquerda)
        day_int = int(day)  
        self.driver.find_element(
            By.XPATH,
            f"//div[contains(@class,'react-datepicker__day') and text()='{day_int}']"
        ).click()

    def fill_subjects(self, subject):
        input_subjects = self.driver.find_element(By.ID, "subjectsInput")
        input_subjects.send_keys(subject)
        input_subjects.send_keys("\n")

    def select_hobby_sports(self):
        self.driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']").click()

    def upload_picture(self, path):
        self.driver.find_element(By.ID, "uploadPicture").send_keys(path)

    def fill_current_address(self, value):
        self.driver.find_element(By.ID, "currentAddress").send_keys(value)

    def select_state(self, state_name):
        self.driver.find_element(By.ID, "react-select-3-input").send_keys(state_name + "\n")

    def select_city(self, city_name):
        self.driver.find_element(By.ID, "react-select-4-input").send_keys(city_name + "\n")

    def submit(self):
        self.driver.find_element(By.ID, "submit").click()

    def wait_for_modal(self):
        self.wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg")))

    def get_result_table(self):
        return self.driver.find_element(By.CLASS_NAME, "table-responsive").text
    
    def wait_for_modal(self):
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
        )

    def get_modal_table_as_dict(self):
       
        rows = self.driver.find_elements(By.XPATH, "//div[@class='table-responsive']//tr")
        result = {}

        for row in rows:
            columns = row.find_elements(By.TAG_NAME, "td")
            if len(columns) == 2:
                key = columns[0].text.strip()
                value = columns[1].text.strip()
                result[key] = value

        return result
    def capture_modal_screenshot(self, folder="screenshots"):
        # Garante que a pasta existe
        if not os.path.exists(folder):
            os.makedirs(folder)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(folder, f"modal_{timestamp}.png")

        self.driver.save_screenshot(file_path)
        return file_path