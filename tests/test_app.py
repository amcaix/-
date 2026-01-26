from playwright.sync_api import Page, expect


def test_app_has_correct_title(page: Page):
    page.goto("http://localhost:8501")
    # To prevent blank screenshots, explicitly wait for a key element to be visible
    expect(page.get_by_role('heading', name='🎈 My new app')).to_be_visible()
    expect(page).to_have_title("My new app")
