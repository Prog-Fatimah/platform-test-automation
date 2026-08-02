# pages/login_page.py
from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page
        # Define locators using data-testid attributes
        self.email_input = page.get_by_test_id("login-email-input")
        self.password_input = page.get_by_test_id("login-password-input")
        self.submit_btn = page.get_by_test_id("login-submit-btn")

    def navigate(self, url: str = "https://nassaqapp.com/login"):
        """Navigates to the login page."""
        self.page.goto(url)

    def login(self, email: str, password: str):
        """Fills in credentials and clicks the submit button."""
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_btn.click()