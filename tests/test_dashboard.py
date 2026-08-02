# tests/test_dashboard.py
from playwright.sync_api import Page, expect


def test_dashboard_loads_without_login(authenticated_page: Page):
    # Navigate directly to the authenticated route
    authenticated_page.goto("https://nassaqapp.com/teacher")

    # Assert an element that actually exists on your teacher home page
    # Example: checking that the page URL contains '/teacher'
    expect(authenticated_page).to_have_url(
        "https://nassaqapp.com/teacher"
    )