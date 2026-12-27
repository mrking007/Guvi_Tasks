import os

from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ZenLoginPage:
    # The page object keeps login locators and actions in one place.
    URL = os.getenv("ZEN_PORTAL_URL", "https://www.zenclass.in/login")
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Enter your mail']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    SIGN_IN_BUTTON = (By.XPATH, "//button[@type='submit' and normalize-space()='Sign in']")
    ERROR_MESSAGE = (
        By.XPATH,
        "//*[self::div or self::p or self::span][@role='alert' "
        "or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'),'error') "
        "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'),'incorrect') "
        "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'),'invalid') "
        "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'),'wrong password')]",
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        try:
            self.driver.get(self.URL)
            self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
            self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        except (TimeoutException, WebDriverException) as error:
            raise RuntimeError("Could not open the Zen Portal login form.") from error

    def inputs_are_available(self):
        email = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        password = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        return email.is_enabled() and password.is_enabled()

    def form_is_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
            self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
            return True
        except TimeoutException:
            return False

    def sign_in_button_is_available(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SIGN_IN_BUTTON))
        return button.is_enabled()

    def click_sign_in(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SIGN_IN_BUTTON))
        button.click()

    def sign_in(self, username, password):
        email = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        email.clear()
        email.send_keys(username)
        password_input.clear()
        password_input.send_keys(password)
        self.click_sign_in()

    def authentication_error_is_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return True
        except TimeoutException:
            return False


class ZenDashboardPage:
    # The dashboard page object owns the logout action.
    LOGOUT_BUTTON = (
        By.XPATH,
        "//*[self::a or self::button][contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'log out') "
        "or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'logout') "
        "or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign out')]",
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.login_url = ZenLoginPage.URL

    def wait_until_open(self):
        try:
            self.wait.until(
                EC.any_of(
                    EC.url_changes(self.login_url),
                    EC.visibility_of_element_located(self.LOGOUT_BUTTON),
                )
            )
        except TimeoutException as error:
            raise AssertionError("The Zen Portal dashboard did not open.") from error

    def log_out(self):
        try:
            button = self.wait.until(EC.element_to_be_clickable(self.LOGOUT_BUTTON))
            button.click()
        except (TimeoutException, WebDriverException) as error:
            raise AssertionError("The Zen Portal logout button was not available.") from error
