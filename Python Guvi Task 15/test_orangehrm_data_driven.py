import os
from datetime import datetime
from pathlib import Path

import pytest
from openpyxl import load_workbook
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


DATA_FILE = Path(__file__).with_name("login_test_data.xlsx")
LOGIN_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
TESTER_NAME = os.getenv("TESTER_NAME", "GUVI Student")


def read_test_cases():
    workbook = load_workbook(DATA_FILE, data_only=True)
    sheet = workbook["Login Tests"]
    headers = {cell.value: index for index, cell in enumerate(sheet[1])}
    cases = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        if row[headers["Test ID"]] is None:
            continue
        cases.append(
            {
                "test_id": str(row[headers["Test ID"]]),
                "username": row[headers["Username"]] or "",
                "password": row[headers["Password"]] or "",
                "expected": row[headers["Expected Result"]],
            }
        )

    workbook.close()
    return cases


def update_test_result(test_id, result):
    workbook = load_workbook(DATA_FILE)
    sheet = workbook["Login Tests"]
    headers = {cell.value: index + 1 for index, cell in enumerate(sheet[1])}
    now = datetime.now()

    for row_number in range(2, sheet.max_row + 1):
        if str(sheet.cell(row_number, headers["Test ID"]).value) == test_id:
            sheet.cell(row_number, headers["Date"], now.strftime("%Y-%m-%d"))
            sheet.cell(row_number, headers["Time of Test"], now.strftime("%H:%M:%S"))
            sheet.cell(row_number, headers["Name of Tester"], TESTER_NAME)
            sheet.cell(row_number, headers["Test Result"], result)
            break

    workbook.save(DATA_FILE)
    workbook.close()


class OrangeHRMLoginPage:
    USERNAME = (By.XPATH, "//input[@name='username']")
    PASSWORD = (By.XPATH, "//input[@name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit' and normalize-space()='Login']")
    DASHBOARD_TITLE = (By.XPATH, "//h6[normalize-space()='Dashboard']")
    LOGIN_ALERT = (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
    FIELD_ERRORS = (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(LOGIN_URL)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD))

    def inputs_are_available(self):
        username = self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        password = self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        return username.is_enabled() and password.is_enabled()

    def submit_login(self, username, password):
        username_input = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        )
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )
        username_input.clear()
        username_input.send_keys(username)
        password_input.clear()
        password_input.send_keys(password)

        button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        button.click()

        self.wait.until(
            EC.any_of(
                EC.visibility_of_element_located(self.DASHBOARD_TITLE),
                EC.visibility_of_element_located(self.LOGIN_ALERT),
                EC.visibility_of_any_elements_located(self.FIELD_ERRORS),
            )
        )

        if self.driver.find_elements(*self.DASHBOARD_TITLE):
            dashboard = self.driver.find_element(*self.DASHBOARD_TITLE)
            if dashboard.is_displayed():
                return "Success"
        return "Failure"

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.mark.parametrize("test_case", read_test_cases(), ids=lambda case: case["test_id"])
def test_orangehrm_login_from_excel(browser, test_case):
    login_page = OrangeHRMLoginPage(browser)
    result = "FAIL"

    try:
        login_page.open()
        assert login_page.inputs_are_available()
        actual_result = login_page.submit_login(
            test_case["username"], test_case["password"]
        )
        assert actual_result == test_case["expected"]

        result = "PASS"
    except (AssertionError, TimeoutException, WebDriverException):
        result = "FAIL"
        raise
    finally:
        update_test_result(test_case["test_id"], result)
