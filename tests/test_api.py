# tests/test_api.py
from playwright.sync_api import Playwright


def test_platform_health_check(playwright: Playwright):
    api_request_context = playwright.request.new_context(
        base_url="https://nassaqapp.com"
    )

    # Issue GET request to a route that exists (e.g., root site)
    response = api_request_context.get("/")

    # Print debug info to terminal
    print(f"\n[DEBUG] Status Code: {response.status}")

    # Assert response status is 200 OK
    assert response.ok, f"Expected 200 OK but got {response.status}"
    assert response.status == 200

    api_request_context.dispose()