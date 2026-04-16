import pytest
from playwright.sync_api import sync_playwright, expect
from models.home_page import HomePage
from models.product_page import ProductPage
from models.cart_page import CartPage
from models.search_results import SearchResultsPage

@pytest.fixture(scope="session")
def persistent_context():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir="user_data",  
            headless=False,
            slow_mo=550
        )
        yield context
        context.close()

@pytest.fixture(scope="function")
def page_logged_in(persistent_context):
    page = persistent_context.pages[0] if persistent_context.pages else persistent_context.new_page()
    
    yield page
    page.close()

@pytest.fixture(scope="function")
def page_not_logged_in():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()

@pytest.fixture()
def cart_with_items(page_logged_in):
    page = page_logged_in

    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)

    home_page.go_to_home_page()
    home_page.handle_continue_shopping_if_present()
    home_page.dismiss_overlay_if_present()

    items = ["9780062836533", "9780060546618"]
    for item in items:
        previous_count = home_page.get_cart_count()
        home_page.search(item)
        search_results_page.add_first_result()
        expect(home_page.cart_count_locator).to_have_text(str(previous_count + 1))

    yield 

@pytest.fixture()
def clean_cart(page_logged_in):
    yield

    cart_page = CartPage(page_logged_in)
    cart_page.go_to_cart()
    cart_page.remove_all_items()