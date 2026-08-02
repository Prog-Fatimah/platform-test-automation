import os
import pytest
from playwright.sync_api import Page, Playwright

STATE_FILE = "state.json"


# 1. Configures standard browser window size for basic/UI tests
@pytest.fixture(scope="function", autouse=True)
def setup_browser_context(page: Page):
    """Configures browser settings before tests."""
    page.set_viewport_size({"width": 1280, "height": 720})
    yield page


# 2. Performs one-time session login before authenticated test suites run
@pytest.fixture(scope="session", autouse=True)
def global_login_state(playwright: Playwright):
    """Logs in ONCE per test session and saves storage state to state.json."""
    if not os.path.exists(STATE_FILE):
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Perform one-time login
        page.goto("https://nassaqapp.com/login")
        page.get_by_test_id("login-email-input").fill("Fatimah@gmail.com")
        page.get_by_test_id("login-password-input").fill("CjdPheNfvH4q65i!")
        page.get_by_test_id("login-submit-btn").click()

        # Wait until navigation completes past the login page
        page.wait_for_url("**/teacher**")

        # Save session tokens
        context.storage_state(path=STATE_FILE)
        browser.close()


# 3. Fixture to launch pre-authenticated browser pages
@pytest.fixture(scope="function")
def authenticated_page(playwright: Playwright):
    """Provides a pre-authenticated browser page with set viewport size."""
    browser = playwright.chromium.launch()
    context = browser.new_context(storage_state=STATE_FILE)
    page = context.new_page()

    # Apply standard resolution to authenticated pages too
    page.set_viewport_size({"width": 1280, "height": 720})

    yield page

    context.close()
    browser.close()