import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class GuviHomePage:
    URL = "https://www.guvi.in/"
    LOGIN_BUTTON = (By.XPATH, "//button[@id='login-btn']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)

    def click_login(self):
        button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        button.click()


class GuviSignInPage:
    URL_PART = "/sign-in/"
    EMAIL_INPUT = (By.XPATH, "//input[@id='iemail']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='ipass']")
    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[contains(@class,'go')][.//span[normalize-space()='Sign in']]",
    )
    EMAIL_ERROR = (By.XPATH, "//*[@id='iemail-err']")
    PASSWORD_ERROR = (By.XPATH, "//*[@id='ipass-err']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get("https://www.guvi.in/sign-in/")
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))

    def inputs_are_available(self):
        email = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        password = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        return email.is_enabled() and password.is_enabled()

    def submit_is_available(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        return button.is_enabled()

    def submit_empty_form(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        button.click()

    def validation_errors_are_visible(self):
        email_error = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_ERROR)
        )
        password_error = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_ERROR)
        )
        return bool(email_error.text.strip() and password_error.text.strip())

    def sign_in(self, username, password):
        email = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        email.clear()
        email.send_keys(username)
        password_input.clear()
        password_input.send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def test_login_button_opens_expected_url(browser):
    home_page = GuviHomePage(browser)
    home_page.open()
    home_page.click_login()

    WebDriverWait(browser, 15).until(
        EC.url_contains(GuviSignInPage.URL_PART)
    )
    assert GuviSignInPage.URL_PART in browser.current_url


def test_username_and_password_inputs_are_visible_and_enabled(browser):
    sign_in_page = GuviSignInPage(browser)
    sign_in_page.open()

    assert sign_in_page.inputs_are_available()


def test_submit_button_is_working(browser):
    sign_in_page = GuviSignInPage(browser)
    sign_in_page.open()

    assert sign_in_page.submit_is_available()
    sign_in_page.submit_empty_form()
    assert sign_in_page.validation_errors_are_visible()


def test_valid_login_with_configured_credentials(browser):
    username = os.getenv("GUVI_USERNAME")
    password = os.getenv("GUVI_PASSWORD")
    if not username or not password:
        pytest.skip("Set GUVI_USERNAME and GUVI_PASSWORD to run the valid-login test.")

    sign_in_page = GuviSignInPage(browser)
    sign_in_page.open()
    sign_in_page.sign_in(username, password)

    WebDriverWait(browser, 20).until(lambda driver: GuviSignInPage.URL_PART not in driver.current_url)
    assert GuviSignInPage.URL_PART not in browser.current_url
