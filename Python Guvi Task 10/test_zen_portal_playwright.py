import os
import re

import pytest
from playwright.sync_api import Page, expect, sync_playwright


class GuviHomePage:
    URL = "https://www.guvi.in/"
    LOGIN_BUTTON = "#login-btn"

    def __init__(self, page: Page):
        self.page = page

    def open_login(self):
        self.page.goto(self.URL)
        login_button = self.page.locator(self.LOGIN_BUTTON).first
        expect(login_button).to_be_visible()
        login_button.click()
        expect(self.page).to_have_url(re.compile(r"/sign-in/"))


class ZenLoginPage:
    URL = "https://v2.zenclass.in/login"
    EMAIL = "input[placeholder='Enter your mail']"
    PASSWORD = "input[placeholder='Enter your password ']"
    SIGN_IN = "button[type='submit']"
    REQUIRED_MESSAGE = "text=Email and password required!"

    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator(self.EMAIL)
        self.password = page.locator(self.PASSWORD)
        self.sign_in_button = page.locator(self.SIGN_IN)

    def open(self):
        self.page.goto(self.URL)
        self.email.wait_for(state="visible", timeout=15000)
        self.password.wait_for(state="visible", timeout=15000)

    def inputs_are_available(self):
        return self.email.is_visible() and self.email.is_enabled() and (
            self.password.is_visible() and self.password.is_enabled()
        )

    def sign_in(self, username, password):
        self.email.fill(username)
        self.password.fill(password)
        self.sign_in_button.click()

    def submit_empty_form(self):
        self.sign_in_button.click()
        expect(self.page.locator(self.REQUIRED_MESSAGE)).to_be_visible()


class ZenDashboardPage:
    LOGOUT = re.compile(r"^(log\s*out|logout|sign\s*out)$", re.IGNORECASE)

    def __init__(self, page: Page):
        self.page = page
        self.logout_button = page.get_by_text(self.LOGOUT).first

    def wait_until_open(self):
        expect(self.logout_button).to_be_visible(timeout=30000)

    def log_out(self):
        self.logout_button.click()


@pytest.fixture
def browser_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        try:
            yield page
        finally:
            browser.close()


def test_login_button_opens_guvi_sign_in(browser_page):
    home = GuviHomePage(browser_page)
    home.open_login()


def test_username_and_password_inputs_are_visible_and_enabled(browser_page):
    login = ZenLoginPage(browser_page)
    login.open()

    assert login.inputs_are_available()


def test_sign_in_button_validates_empty_fields(browser_page):
    login = ZenLoginPage(browser_page)
    login.open()

    expect(login.sign_in_button).to_be_visible()
    expect(login.sign_in_button).to_be_enabled()
    login.submit_empty_form()


def test_unsuccessful_login_is_rejected(browser_page):
    login = ZenLoginPage(browser_page)
    login.open()
    login.sign_in("invalid.user@example.com", "wrong-password")

    error = browser_page.get_by_text(
        re.compile(r"invalid|incorrect|wrong|failed|unable", re.IGNORECASE)
    ).first
    expect(error).to_be_visible(timeout=15000)


def test_successful_login_and_logout(browser_page):
    username = os.getenv("ZEN_USERNAME")
    password = os.getenv("ZEN_PASSWORD")
    if not username or not password:
        pytest.skip("Set ZEN_USERNAME and ZEN_PASSWORD to run this test.")

    login = ZenLoginPage(browser_page)
    login.open()
    login.sign_in(username, password)

    dashboard = ZenDashboardPage(browser_page)
    dashboard.wait_until_open()
    dashboard.log_out()
    login.email.wait_for(state="visible", timeout=20000)
