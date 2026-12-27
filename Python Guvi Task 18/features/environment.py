import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from pages.zen_portal_pages import ZenDashboardPage, ZenLoginPage


def before_scenario(context, scenario):
    # Give every scenario a clean browser session.
    context.driver = webdriver.Chrome()
    context.login_page = ZenLoginPage(context.driver)
    context.dashboard_page = ZenDashboardPage(context.driver)


def after_scenario(context, scenario):
    if not hasattr(context, "driver"):
        return

    try:
        if scenario.status == "failed":
            # Add a screenshot to the Allure result to help diagnose failures.
            allure.attach(
                context.driver.get_screenshot_as_png(),
                name="failed-scenario",
                attachment_type=AttachmentType.PNG,
            )
    except WebDriverException:
        pass
    finally:
        context.driver.quit()
