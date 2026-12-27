import pytest
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


DEMO_URL = "https://jqueryui.com/droppable/"


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def open_demo(browser):
    browser.get(DEMO_URL)
    wait = WebDriverWait(browser, 15)
    wait.until(
        EC.frame_to_be_available_and_switch_to_it(
            (By.CSS_SELECTOR, "iframe.demo-frame")
        )
    )

    source = wait.until(EC.visibility_of_element_located((By.ID, "draggable")))
    target = wait.until(EC.visibility_of_element_located((By.ID, "droppable")))
    return source, target


def test_drag_box_into_target(browser):
    source, target = open_demo(browser)

    ActionChains(browser).drag_and_drop(source, target).perform()

    WebDriverWait(browser, 10).until(
        EC.text_to_be_present_in_element((By.ID, "droppable"), "Dropped!")
    )
    assert target.text == "Dropped!"


def test_drag_box_outside_target_does_not_drop(browser):
    source, target = open_demo(browser)

    ActionChains(browser).click_and_hold(source).move_by_offset(0, 180).release().perform()

    assert target.text == "Drop here"
