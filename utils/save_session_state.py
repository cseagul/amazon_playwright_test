from playwright.sync_api import sync_playwright

def save_login_state():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(headless=False, user_data_dir="./user_data")

        page = context.new_page()
        page.goto("https://www.amazon.com")

        print("Please log in manually...")
        page.pause()  

        context.storage_state(path="auth.json")
        context.close()

save_login_state()
