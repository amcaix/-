import re
from playwright.sync_api import Page, expect


def test_verify_streamlit_app(page: Page):
    page.goto("http://localhost:8501")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("My New App"))

    # verify the favicon is a balloon
    favicon_link = page.locator("link[rel='shortcut icon']")
    expect(favicon_link).to_have_attribute("href", re.compile("🎈"))

    # take a screenshot
    page.screenshot(path="screenshot.png")
