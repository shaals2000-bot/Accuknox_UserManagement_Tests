from playwright.sync_api import Page, expect
import re

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    def open(self):
        self.page.goto(self.url)

    def login(self, username: str, password: str):
        # Fill login form
        self.page.fill('input[name="username"]', username)
        self.page.fill('input[name="password"]', password)
        self.page.click('button[type="submit"]')

        # Wait for dashboard page
        expect(self.page).to_have_url(re.compile(".dashboard."), timeout=10000)