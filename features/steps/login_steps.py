# features/steps/login_steps.py
from behave import given, when, then
from playwright.sync_api import expect

SAUCE_URL = "https://www.saucedemo.com/"
VALID_PASSWORD = "secret_sauce"


# ---------- GIVEN ----------
@given("the user is on the Sauce Demo login page")
def step_open_login_page(context):
    context.page.goto(SAUCE_URL)


@given('the user is logged in as "{username}"')
def step_user_logged_in(context, username):
    context.page.goto(SAUCE_URL)
    context.page.fill("#user-name", username)
    context.page.fill("#password", VALID_PASSWORD)
    context.page.click("#login-button")
    assert "inventory.html" in context.page.url


# ---------- WHEN ----------
@when('the user logs in with username "{username}" and correct password')
def step_login_valid_user(context, username):
    context.page.fill("#user-name", username)
    context.page.fill("#password", VALID_PASSWORD)
    context.page.click("#login-button")


@when("the user logs in with invalid credentials")
def step_login_invalid(context):
    context.page.fill("#user-name", "invalid_user")
    context.page.fill("#password", "wrong_password")
    context.page.click("#login-button")


@when('the user logs in as "{username}"')
def step_login_by_username(context, username):
    context.page.fill("#user-name", username)
    context.page.fill("#password", VALID_PASSWORD)
    context.page.click("#login-button")


@when("the user logs out from the system")
def step_logout(context):
    context.page.click("#react-burger-menu-btn")
    context.page.click("#logout_sidebar_link")


# ---------- THEN ----------
@then("the product inventory page should be displayed")
def step_verify_inventory_page(context):
    assert "inventory.html" in context.page.url


@then("the login page should be displayed")
def step_verify_login_page(context):
    assert "login.html" in context.page.url