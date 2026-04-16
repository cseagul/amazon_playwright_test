from playwright.sync_api import Page, Locator
from playwright.sync_api import expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from models.base_page import BasePage
from config.config import BASE_URL

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.logo: Locator = page.locator("#nav-logo-sprites")       
        self.search_bar: Locator = page.locator("#twotabsearchtextbox")
        self.main_menu: Locator = page.locator("#nav-main")
        self.customer_service_link: Locator = page.get_by_role(
            "link", name="Customer Service"
        )

    def go_to_home_page(self) -> None:
        self.go_to(BASE_URL)

    def handle_continue_shopping_if_present(self):
        button = self.page.get_by_role("button", name="Continue shopping")
        try:
            button.wait_for(state="visible", timeout=3000)
            button.click()
        except PlaywrightTimeoutError:
            pass

    def validate_main_menu(self, menu_items: list[str]) -> None:
        expect(self.main_menu).to_be_visible()

        for item in menu_items:
            locator = self.page.get_by_role("link", name=item, exact=True)
            expect(locator).to_be_visible()

    def dismiss_overlay_if_present(self) -> None:
        dismiss_button = self.page.locator("input[data-action-type='DISMISS']")

        try:
            dismiss_button.wait_for(state="visible", timeout=3000)
            dismiss_button.click()
        except PlaywrightTimeoutError:
            pass

    def go_to_customer_service(self) -> None:
        self.customer_service_link.click()