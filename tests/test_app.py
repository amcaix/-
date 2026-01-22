from playwright.sync_api import Page, expect


def test_page_has_correct_title(page: Page):
    page.goto("http://localhost:8501")
    expect(page).to_have_title("My New App")
