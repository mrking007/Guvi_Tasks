import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class WorldPopulationPage:
    URL = (
        "https://www.theworldcounts.com/challenges/planet-earth/"
        "state-of-the-planet/world-population-clock-live"
    )
    POPULATION_XPATH = (
        "//p[normalize-space()='World population']"
        "/ancestor::div[contains(@class,'hero-cine__label')]"
        "/preceding-sibling::div[@data-controller='counter']"
        "//div[@data-counter-target='display']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.POPULATION_XPATH))
        )

    def get_population(self):
        population = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.POPULATION_XPATH))
        )
        return population.text


def test_print_population_until_ctrl_c():
    driver = webdriver.Chrome()
    page = WorldPopulationPage(driver)

    try:
        page.open()
        print("Live world population. Press Ctrl+C to stop.")

        while True:
            print(f"\rWorld population: {page.get_population()}", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        driver.quit()
