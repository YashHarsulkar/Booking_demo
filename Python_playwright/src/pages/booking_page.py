from playwright.sync_api import Page

class BookingPage:

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto("https://automationintesting.online/")

    def select_room(self):
        self.page.get_by_role("link", name="Book Now", exact=True).click()
        self.page.get_by_role("link", name="Book now").first.click()

    def select_date(self):
        self.page.get_by_role("button", name="Today").click()
        self.page.get_by_role("button", name="Reserve Now").click()

    def fill_details(self, first, last, email, phone):
        self.page.get_by_role("textbox", name="Firstname").fill(first)
        self.page.get_by_role("textbox", name="Lastname").fill(last)
        self.page.get_by_role("textbox", name="Email").fill(email)
        self.page.get_by_role("textbox", name="Phone").fill(phone)

    def confirm_booking(self):
        self.page.get_by_role("button", name="Reserve Now").click()

    def booking_success_message(self):
        return self.page.get_by_text("Booking Confirmed")