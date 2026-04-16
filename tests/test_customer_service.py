from models.home_page import HomePage
from models.customer_service_page import CustomerServicePage
from models.tracking_page import TrackingPackagePage
from models.help_search_results_page import HelpSearchResultsPage
from tests.conftest import page_not_logged_in


# TODO: create fixture before test that starts on customer service page while not logged in

def test_go_to_track_your_package(page_not_logged_in):
    page = page_not_logged_in

    home_page = HomePage(page)
    customer_service_page = CustomerServicePage(page)
    menu_items = [
        "Today's Deals", "Customer Service", "Gift Cards", "Registry", "Prime Video"
    ]

    home_page.go_to_home_page()
    home_page.handle_continue_shopping_if_present()
    home_page.validate_main_menu(menu_items)
    home_page.dismiss_overlay_if_present()
    home_page.go_to_customer_service()

    customer_service_page.verify_on_customer_service_page()
    customer_service_page.click_where_is_my_stuff()
    tracking_customer_page = customer_service_page.create_tracking_package_page()
    tracking_customer_page.verify_on_tracking_page()


def test_customer_service_search(page_not_logged_in):
    page = page_not_logged_in

    home_page = HomePage(page)
    customer_service_page = CustomerServicePage(page)
    help_search_results_page = HelpSearchResultsPage(page)

    home_page.go_to_home_page()
    home_page.handle_continue_shopping_if_present()
    home_page.dismiss_overlay_if_present()
    home_page.go_to_customer_service()

    customer_service_page.verify_on_customer_service_page()
    customer_service_page.search_customer_service("Amazon Prime")
    help_search_results_page.verify_is_search_results_with_text("Amazon Prime")
