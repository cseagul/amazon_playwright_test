from playwright.sync_api import Page, Locator, expect


class SearchResultsPage:
    def __init__(self, page: Page):
        self.page = page

        # self.results: Locator = page.locator("button[name='submit.addToCart'][aria-label='Add to cart']")
        self.add_to_cart_results: Locator = page.locator("button[name='submit.addToCart']", has_text="Add to cart")

    def add_first_result(self) -> None:
        expect(self.add_to_cart_results.first).to_be_visible()
        self.add_to_cart_results.first.wait_for(state="attached")
        self.add_to_cart_results.first.click()

    def add_specific_item_to_cart(self, item_name: str) -> None:
       product_cart = self.page.locator(".puis-card-container").filter(has_text=item_name)
       expect(product_cart.first).to_be_visible()
       product_cart.first.wait_for(state="attached")
       add_to_cart_btn = product_cart.first.get_by_role("button", name="Add to cart")
       add_to_cart_btn.click()
       self.check_item_in_sidebar(item_name)

    def check_item_in_sidebar(self, item_name: str) -> None:
       sidebar = self.page.locator("#ewc-content")
       active_cart = sidebar.locator(".ewc-active-cart")
       product_image = active_cart.get_by_alt_text(item_name, exact=False).filter(visible=True)
       expect(product_image).to_be_visible()

