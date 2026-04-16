from playwright.sync_api import Page, Locator


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_count_locator = self.page.locator("#nav-cart-count")

    def go_to(self, url: str) -> None:
        self.page.goto(url)

    def click(self, locator: Locator) -> None:
        locator.click()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()

    def get_text(self, locator: Locator) -> str:
        return locator.inner_text()
    
    def search(self, text: str):
        search_input = self.page.locator("#twotabsearchtextbox")
        search_input.fill(text)
        search_input.press("Enter")

    def get_cart_count(self) -> int:
        text = self.cart_count_locator.inner_text().strip()

        return int(text) if text else 0

    def validate_cart_count(self, expected: int) -> bool:
        return self.get_cart_count() == expected