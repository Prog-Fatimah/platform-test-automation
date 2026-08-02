# tests/test_login.py
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_successful_login(page: Page):
    # Initialize the Page Object
    login_page = LoginPage(page)

    # 1. Navigate to the login page
    login_page.navigate()

    # 2. Perform login action
    login_page.login("Fatimah@gmail.com", "CjdPheNfvH4q65i!")

    # 3. Assertion (keep assertions inside the test script)
    expect(page).not_to_have_url("https://nassaqapp.com/login")