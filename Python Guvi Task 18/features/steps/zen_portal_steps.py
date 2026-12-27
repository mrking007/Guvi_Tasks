import os

import allure
from behave import given, when, then


def valid_credentials():
    # Keep personal credentials outside source control.
    username = os.getenv("ZEN_USERNAME")
    password = os.getenv("ZEN_PASSWORD")
    if not username or not password:
        raise RuntimeError(
            "Set ZEN_USERNAME and ZEN_PASSWORD before running valid-login scenarios."
        )
    return username, password


@given("the Zen Portal login page is open")
@allure.step("Open the Zen Portal login page")
def open_login_page(context):
    context.login_page.open()


@when("I sign in with my saved valid credentials")
@allure.step("Sign in with configured valid credentials")
def sign_in_with_valid_credentials(context):
    username, password = valid_credentials()
    context.login_page.sign_in(username, password)


@when('I sign in with "{username}" and "{password}"')
@allure.step("Submit invalid credentials")
def sign_in_with_invalid_credentials(context, username, password):
    context.login_page.sign_in(username, password)


@when("I click the Sign in button with empty fields")
@allure.step("Click Sign in with empty fields")
def click_sign_in_without_credentials(context):
    context.login_page.click_sign_in()


@when("I log out of the Zen Portal")
@allure.step("Log out of the Zen Portal")
def log_out(context):
    context.dashboard_page.log_out()


@then("the Zen Portal dashboard should open")
@allure.step("Confirm that the dashboard opened")
def dashboard_should_open(context):
    context.dashboard_page.wait_until_open()


@then("an authentication error should be displayed")
@allure.step("Check the authentication error")
def authentication_error_should_be_displayed(context):
    assert context.login_page.authentication_error_is_visible(), (
        "The portal did not show a visible authentication error."
    )


@then("the username and password inputs should be visible and enabled")
@allure.step("Validate username and password inputs")
def login_inputs_should_be_available(context):
    assert context.login_page.inputs_are_available()


@then("the login form should remain visible")
@allure.step("Confirm the login form remains open")
def login_form_should_remain_visible(context):
    assert context.login_page.form_is_visible()


@then("the Zen Portal login page should be visible")
@allure.step("Confirm logout returned to the login page")
def login_page_should_be_visible(context):
    assert context.login_page.form_is_visible()
