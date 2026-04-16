from playwright.sync_api import Page, Locator, expect
from models.base_page import BasePage


class HelpSearchResultsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def verify_is_search_results_with_text(self, search_results_name: str) -> None:
        locator = self.page.locator("h2 a", has_text=search_results_name).first
        expect(locator).to_be_visible()
