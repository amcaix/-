from playwright.sync_api import Page, expect


def test_app_has_correct_title(page: Page):
    page.goto("http://localhost:8501")
    # Wait for the app to be fully loaded
    expect(page.get_by_role("heading", name="My new app")).to_be_visible()
    expect(page).to_have_title("My New App")
