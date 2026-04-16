from playwright.sync_api import Page, Locator, expect
from models.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.add_to_cart_button = page.locator("#add-to-cart-button")

    def add_to_cart(self):
        self.add_to_cart_button.wait_for(state="visible", timeout=5000)
        self.add_to_cart_button.click()

    def change_item_color(self, text: str) -> None:
        color_btn = self.page.locator("li").filter(has=self.page.get_by_alt_text(text))
        color_btn.click()

    def confirm_item_successfully_added(self) -> None:
        success_msg = self.page.get_by_role("heading", name="Added to cart")
        success_msg.wait_for(state="visible", timeout=5000)
        expect(success_msg).to_be_visible()

    def go_to_cart(self) -> None:
        go_to_cart_btn = self.page.get_by_role("link", name="Go to cart").first
        go_to_cart_btn.click()

    def proceed_to_checkout(self) -> None:
        checkout_btn = self.page.get_by_role("button", name="Proceed to checkout")
        checkout_btn.click()