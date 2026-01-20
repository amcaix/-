import re
from playwright.sync_api import Page, expect


def test_homepage_has_correct_title(page: Page):
    page.goto("http://localhost:8501")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("My New App"))

    # capture a screenshot
    page.screenshot(path="screenshot.png")
