import src.pages.Booking
from playwright.sync_api import expect

from src.pages.booking_page import BookingPage


def test_successful_room_booking(page):
    booking = BookingPage(page)

    booking.open()
    booking.select_room()
    booking.select_date()
    booking.fill_details("John", "Doe", "john@gmail.com", "9876543210")
    booking.confirm_booking()

    expect(booking.booking_success_message()).to_be_visible()


def test_booking_without_email(page):
    booking = BookingPage(page)

    booking.open()
    booking.select_room()
    booking.select_date()
    booking.fill_details("John", "Doe", "", "9876543210")
    booking.confirm_booking()

    expect(page.get_by_text("Email is required")).to_be_visible()