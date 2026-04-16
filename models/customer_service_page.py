from playwright.sync_api import Page, Locator, expect
from models.base_page import BasePage
from models.tracking_page import TrackingPackagePage


class CustomerServicePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_header: Locator = page.get_by_role(
            "heading", name="Welcome to Amazon Customer Service"
        )
        self.search_input: Locator = page.locator("#hubHelpSearchInput")
        self.where_is_my_stuff: Locator = page.get_by_text("Where's my stuff", exact=True)
        self.track_your_package: Locator = page.locator(".fs-match-card-title:visible", has_text="Track your package")

    def verify_on_customer_service_page(self) -> None:
        expect(self.page_header).to_be_visible()

    def click_where_is_my_stuff(self) -> None:
        expect(self.where_is_my_stuff).to_be_visible()
        self.where_is_my_stuff.click()

    def create_tracking_package_page(self) -> Page:
        expect(self.track_your_package).to_be_visible()
        with self.page.expect_popup() as popup_info:
            self.track_your_package.click()
        
        new_page = popup_info.value
        new_page.wait_for_load_state()
        return TrackingPackagePage(new_page)
   
    def search_customer_service(self, query: str) -> None:
        expect(self.search_input).to_be_visible()
        self.search_input.fill(query)
        self.search_input.press("Enter")
 