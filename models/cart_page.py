from playwright.sync_api import Page, Locator, expect
from models.base_page import BasePage
from config.config import BASE_URL

class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_container = self.page.locator("#activeCartViewForm")
        self.delete_buttons = self.cart_container.get_by_role("button", name="Delete", exact=False)

    def go_to_cart(self):
        self.page.goto(f"{BASE_URL}/gp/cart/view.html")

    def remove_all_items(self):
        while True:
            current_buttons = self.delete_buttons.filter(visible=True)
            previous_cart_count = self.get_cart_count()

            if current_buttons.count() == 0:
                break

            current_buttons.first.click()
            expect(self.cart_count_locator).not_to_have_text(str(previous_cart_count))

    def is_eligible_for_free_shipping(self) -> bool:
        message_locator = self.page.get_by_text("Your order qualifies for FREE delivery.")
        try:
            expect(message_locator).to_be_visible(timeout=3000)
            return True
        except AssertionError:
            return False
        
    def increase_item_quantity(self, item_name: str, quantity: int) -> None:
        item_container = self.page.locator(".sc-list-item-content").filter(has_text=item_name)
        plus_button = item_container.locator('button[data-a-selector="increment"]')
        for _ in range(quantity):
            plus_button.click()
            item_container.locator(".a-spinner").wait_for(state="hidden")