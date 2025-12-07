# tests/test_practice_form.py
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.practice_form_page import PracticeFormPage


@pytest.fixture
def driver():
    options = Options()
    #options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_submit_practice_form_success(driver):

    # ===== DADOS DE TESTE =====
    first_name = "João"
    last_name = "Silva"
    email = "joao@email.com"
    mobile = "9999999999"
    birth_date_day = "05"
    birth_date_month = "October"
    birth_date_year = "1990"
    birth_date = f"{birth_date_day} {birth_date_month},{birth_date_year}"
    subject = "Maths"
    hobby = "Sports"
    address = "Rua dos Testes, 123"
    state = "NCR"
    city = "Delhi"

    # ===== EXECUÇÃO =====
    page = PracticeFormPage(driver)
    page.open()

    page.fill_first_name(first_name)
    page.fill_last_name(last_name)
    page.fill_email(email)
    page.select_gender_male()
    page.fill_mobile(mobile)
    page.select_birth_date(birth_date_day, birth_date_month, birth_date_year)
    page.fill_subjects(subject)
    page.select_hobby_sports()

    file_path = os.path.abspath("resources/test_data/student_photo.jpg")
    page.upload_picture(file_path)

    page.fill_current_address(address)
    page.select_state(state)
    page.select_city(city)

    page.submit()
    page.wait_for_modal()

    
   
    # ===== CAPTURA DA TABELA DO MODAL =====
    modal_data = page.get_modal_table_as_dict()
    screenshot_path = page.capture_modal_screenshot()
    print(f"Screenshot da modal salvo em: {screenshot_path}")

    # ===== VALIDAÇÕES COMPLETAS =====
    assert modal_data["Student Name"] == f"{first_name} {last_name}"
    assert modal_data["Student Email"] == email
    assert modal_data["Gender"] == "Male"
    assert modal_data["Mobile"] == mobile
    assert modal_data["Date of Birth"] == birth_date
    assert modal_data["Subjects"] == subject
    assert modal_data["Hobbies"] == hobby
    assert modal_data["Picture"] != ""   # só valida que foi enviado
    assert modal_data["Address"] == address
    assert modal_data["State and City"] == f"{state} {city}"
    