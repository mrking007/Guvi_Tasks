import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class GuviHomePage:
    URL = "https://www.guvi.in/"
    COURSES = (By.XPATH, "//p[normalize-space()='Courses']")
    LOGIN_BUTTONS = (By.XPATH, "//button[normalize-space()='Login']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_any_elements_located(self.COURSES))

    def visible_courses(self):
        return self.wait.until(EC.visibility_of_any_elements_located(self.COURSES))[0]

    def visible_login_button(self):
        return self.wait.until(
            EC.visibility_of_any_elements_located(self.LOGIN_BUTTONS)
        )[0]


@pytest.fixture
def guvi_page():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    driver = webdriver.Chrome(options=options)
    page = GuviHomePage(driver)
    page.open()
    yield page
    driver.quit()


def test_find_parent_and_first_child_with_relative_xpath(guvi_page):
    courses = guvi_page.visible_courses()
    parent = courses.find_element(By.XPATH, "..")
    first_child = parent.find_element(By.XPATH, "./*[1]")

    assert first_child.text == "Courses"


def test_find_second_following_sibling(guvi_page):
    courses = guvi_page.visible_courses()
    menu_item = courses.find_element(
        By.XPATH, "ancestor::div[contains(@class,'group relative')][1]"
    )
    second_sibling = menu_item.find_elements(By.XPATH, "following-sibling::*[2]")

    assert len(second_sibling) == 1
    assert second_sibling[0].is_displayed()


def test_find_parent_of_element_with_href(guvi_page):
    link = guvi_page.wait.until(
        EC.presence_of_element_located((By.XPATH, "(//a[@href])[1]"))
    )
    parent = link.find_element(By.XPATH, "parent::*")

    assert parent.tag_name


def test_find_all_ancestors(guvi_page):
    login = guvi_page.visible_login_button()
    ancestors = login.find_elements(By.XPATH, "ancestor::*")

    assert ancestors


def test_find_all_following_siblings(guvi_page):
    login = guvi_page.visible_login_button()
    siblings = login.find_elements(By.XPATH, "following-sibling::*")

    assert siblings


def test_find_all_preceding_elements(guvi_page):
    login = guvi_page.visible_login_button()
    preceding = login.find_elements(By.XPATH, "preceding::*")

    assert preceding
