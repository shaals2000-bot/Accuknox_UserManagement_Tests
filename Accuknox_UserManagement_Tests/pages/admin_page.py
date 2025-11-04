from playwright.sync_api import Page
import random

class AdminPage:
    def __init__(self, page: Page):
        self.page = page
        self.admin_menu = page.locator("span:has-text('Admin')")
        self.add_button = page.locator('button:has-text("Add")')
        self.role_dropdown = page.locator('(//div[@class="oxd-select-text-input"])[1]')
        self.employee_name_input = page.locator('input[placeholder="Type for hints..."]')
        self.username_input = page.locator('(//input[@class="oxd-input oxd-input--active"])[2]')
        self.status_dropdown = page.locator('(//div[@class="oxd-select-text-input"])[2]')
        self.password_input = page.locator('(//input[@type="password"])[1]')
        self.confirm_password_input = page.locator('(//input[@type="password"])[2]')
        self.save_button = page.locator('button:has-text("Save")')

        # Search user locators
        self.search_username_input = page.locator('(//input[@class="oxd-input oxd-input--active"])[1]')
        self.search_button = page.locator('button:has-text("Search")')

    def open_admin_page(self):
        """Navigate to Admin module"""
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")

    def add_user(self, role: str, employee_name: str, username: str, status: str, password: str):
        """Add a new user"""
        self.add_button.click()
        self.page.wait_for_timeout(1000)

        # Select role
        self.role_dropdown.click()
        self.page.get_by_role("option", name=role).click()

        # Type a single letter and select random suggestion
        self.employee_name_input.fill("a")
        self.page.wait_for_timeout(2000)
        suggestions = self.page.locator(".oxd-autocomplete-option")
        count = suggestions.count()

        if count > 0:
            random_index = random.randint(0, count - 1)
            suggestions.nth(random_index).click()
        else:
            raise Exception("No employee suggestions found while typing 'a'")

        # Fill username
        self.username_input.fill(username)

        # Select status
        self.status_dropdown.click()
        self.page.get_by_role("option", name=status).click()

        # Fill password and confirm password
        self.password_input.fill(password)
        self.confirm_password_input.fill(password)

        # Save user
        self.save_button.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(2000)

    def search_user(self, username: str):
        """Search for the newly added user"""
        self.search_username_input.fill(username)
        self.search_button.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(2000)