from playwright.sync_api import Page, Locator, expect

class TrackingPackagePage:
    def __init__(self, page: Page):
        self.page = page
        self.tracking_page_header: Locator = page.locator("h1", has_text="Tracking your package")

    def verify_on_tracking_page(self):
        expect(self.tracking_page_header).to_be_visible()