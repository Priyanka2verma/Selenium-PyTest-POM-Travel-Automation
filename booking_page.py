from driver import driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep, time


class BookingPage:

    def __init__(self, driver):
        self.driver = driver

    def switch_to_new_window(self):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])

    def click_book_now(self):
        element = WebDriverWait(self.driver, 40).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.='Book now']"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.driver.execute_script("arguments[0].click();", element)

    def select_bengaluru(self):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//a[.='Bengaluru, BLR']"))
        )
        self.driver.execute_script("arguments[0].click();", element)

    def select_date_20(self):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "(//span[.='20'])[1]"))
        )
        element.click()

    def select_adults_and_child(self):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//span[contains(normalize-space(.),'2 Adults') and contains(normalize-space(.),'1 Child')]"))
        )
        element.click()

    def confirm_changes(self):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.='Confirm Changes']"))
        )
        element.click()
    sleep(3)
    """
    def select_child1_age(self, age2):
        from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException

        attempts = 0
        while attempts < 3:  # 3 try limit
            try:
                # locate dropdown fresh every attempt
                child1_age_dropdown = WebDriverWait(self.driver, 20).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "select[aria-label='Select age for child 1']"))
                )
                select = Select(child1_age_dropdown)
                select.select_by_visible_text(str(age2))
                break
            except (StaleElementReferenceException, NoSuchElementException):
                attempts += 1
                print(f"Retry selecting child age, attempt {attempts}")

    def add_extra_bed(self):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Add extra bed for child']"))
        )
        element.click()

    print("Current URL:", driver.current_url)
    driver.save_screenshot("before_next.png")

    def next_select_itinerary(self):
        wait = WebDriverWait(self.driver, 30)

        # Page fully load hone do
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

        next_btn = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[contains(text(),'Next')]")
            )
        )

        # Scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", next_btn)
        sleep(2)

        # JS click (best for dynamic sites)
        self.driver.execute_script("arguments[0].click();", next_btn)

    def enter_mobile(self, number):
        element = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="Enter your mobile number"]'))
        )
        element.send_keys(number)

    def select_language(self, lang="hindi"):
        element = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, f"//span[.='{lang}']"))
        )
        element.click()
  """