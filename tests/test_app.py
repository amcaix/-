import pytest
from playwright.sync_api import Page, expect


def test_app_has_correct_title(page: Page):
    """
    Tests that the Streamlit app has the correct page title.
    """
    page.goto("http://localhost:8501")
    # Wait for the title to be set correctly
    expect(page).to_have_title("My New App")
