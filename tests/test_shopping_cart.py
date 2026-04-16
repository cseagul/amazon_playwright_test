import pytest
from models.home_page import HomePage
from models.cart_page import CartPage
from models.search_results import SearchResultsPage
from models.product_page import ProductPage 
from tests.conftest import page_logged_in, clean_cart, cart_with_items

pytestmark = pytest.mark.usefixtures("cart_with_items", "clean_cart")

def test_add_items_to_cart(page_logged_in):
    item_search_query = "Personal Electric Pencil Sharpener, Powerful Stall-Free Motor, High Capacity Shavings Tray, Blue (EPS4-BLUE)"
    # didn't have exact item in stock, added similar one instead
    item_name = "Office Electric Pencil Sharpener, Heavy Duty Powerful Stall-Free Motor, High Capacity Shavings Tray, for Office or Classroom, Black"
    item_url = "https://www.amazon.com/Scissors-iBayam-Crafting-Scrapbooking-Knitting/dp/B07H3QKN2Z"

    page = page_logged_in
    home_page = HomePage(page)
    cart_page = CartPage(page)
    search_results_page = SearchResultsPage(page)
    products_page = ProductPage(page)

    home_page.go_to_home_page()
    home_page.search(item_search_query)

    search_results_page.add_specific_item_to_cart(item_name)

    home_page.go_to(item_url)
    products_page.change_item_color("Yellow, Grey, Blue")
    products_page.add_to_cart()
    products_page.confirm_item_successfully_added()
    products_page.go_to_cart()

    assert cart_page.is_eligible_for_free_shipping() is False
    cart_page.increase_item_quantity(item_name, 3)
    assert cart_page.is_eligible_for_free_shipping() is True





