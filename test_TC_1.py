import pytest
from driver import driver
from selenium import webdriver
from home_page import HomePage
from booking_page import BookingPage


import time

@pytest.mark.usefixtures("setup")
class TestBooking:

    def test_complete_booking_flow(self, setup):
        driver = setup
        home = HomePage(driver)
        booking = BookingPage(driver)

        # Step 1
        home.open_url("https://pickyourtrail.com/")

        # Step 2-4
        home.click_holiday_package()
        home.click_dubai_package()
        home.click_view_itinerary()

        # Step 5: switch window & click book now
        booking.switch_to_new_window()
        booking.click_book_now()

        # Step 6-12
        booking.select_bengaluru()
        booking.select_date_20()
        booking.select_adults_and_child()
        booking.confirm_changes()
        '''
        booking.select_child1_age(2)
        booking.add_extra_bed()
        booking.next_select_itinerary()
        booking.enter_mobile("4484544845")
        booking.select_language("hindi")
'''
