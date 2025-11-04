from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.admin_page import AdminPage

def test_user_management():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)
        page = browser.new_page()

        # Step 1: Login
        login = LoginPage(page)
        login.open()
        login.login("Admin", "admin123")

        # Step 2: Go to Admin → Add User
        admin = AdminPage(page)
        admin.open_admin_page()
        admin.add_user(
            role="Admin",
            employee_name="a",  # just triggers dropdown
            username="Shalini#s",
            status="Enabled",
            password="admin123"
        )

        # Step 3: Search the newly added user
        admin.search_user("Shalini#s")

        browser.close()