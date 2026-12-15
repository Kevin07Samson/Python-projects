
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import NoSuchElementException
import os
import time


ACCOUNT_EMAIL = "your_email@test.com"
ACCOUNT_PASSWORD = "your_password"
GYM_URL = "https://appbrewery.github.io/gym/"


def retry(func, retries=7, description=None):
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {description} - {e}")
            if attempt == retries - 1:
                raise
            time.sleep(1)


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)
driver.get(GYM_URL)

wait = WebDriverWait(driver, 5)


# STEP 1: LOGIN

def login():
    login_btn = wait.until(
        ec.element_to_be_clickable((By.ID, "login-button"))
    )
    login_btn.click()

    email_input = wait.until(
        ec.presence_of_element_located((By.ID, "email-input"))
    )
    email_input.clear()
    email_input.send_keys(ACCOUNT_EMAIL)

    password_input = driver.find_element(By.ID, "password-input")
    password_input.clear()
    password_input.send_keys(ACCOUNT_PASSWORD)

    submit_btn = driver.find_element(By.ID, "submit-button")
    submit_btn.click()

    wait.until(
        ec.presence_of_element_located((By.ID, "schedule-page"))
    )

    print("Successfully logged in!")


retry(login, description="Login")


# STEP 2: FIND AND BOOK CLASSES

booked_count = 0
waitlist_count = 0
already_booked_count = 0

processed_classes = []


def book_class(card):
    global booked_count, waitlist_count, already_booked_count

    day_group = card.find_element(
        By.XPATH,
        "./ancestor::div[contains(@id, 'day-group-')]"
    )

    day_title = day_group.find_element(By.TAG_NAME, "h2").text

    if "Tue" in day_title or "Thu" in day_title:

        time_text = card.find_element(
            By.CSS_SELECTOR,
            "p[id^='class-time-']"
        ).text

        if "6:00 PM" in time_text:

            class_name = card.find_element(
                By.CSS_SELECTOR,
                "h3[id^='class-name-']"
            ).text

            class_info = f"{class_name} on {day_title}"

            button = card.find_element(
                By.CSS_SELECTOR,
                "button[id^='book-button-']"
            )

            if button.text == "Booked":
                print(f"Already booked: {class_info}")
                already_booked_count += 1
                processed_classes.append(f"[Booked] {class_info}")

            elif button.text == "Waitlisted":
                print(f"Already on waitlist: {class_info}")
                already_booked_count += 1
                processed_classes.append(f"[Waitlisted] {class_info}")

            elif button.text == "Book Class":
                button.click()

                wait.until(
                    lambda d: button.text == "Booked"
                )

                print(f"Successfully booked: {class_info}")
                booked_count += 1
                processed_classes.append(f"[New Booking] {class_info}")

            elif button.text == "Join Waitlist":
                button.click()

                wait.until(
                    lambda d: button.text == "Waitlisted"
                )

                print(f"Joined waitlist: {class_info}")
                waitlist_count += 1
                processed_classes.append(f"[New Waitlist] {class_info}")


class_cards = driver.find_elements(
    By.CSS_SELECTOR,
    "div[id^='class-card-']"
)

for card in class_cards:
    retry(
        lambda c=card: book_class(c),
        description="Booking class"
    )


# STEP 3: BOOKING SUMMARY

total_booked = (
    already_booked_count +
    booked_count +
    waitlist_count
)

print("\n--- BOOKING SUMMARY ---")
print(f"New bookings: {booked_count}")
print(f"New waitlist entries: {waitlist_count}")
print(f"Already booked/waitlisted: {already_booked_count}")
print(f"Total classes processed: {total_booked}")


# STEP 4: VERIFY BOOKINGS

def get_my_bookings():
    my_bookings_link = driver.find_element(
        By.ID,
        "my-bookings-link"
    )
    my_bookings_link.click()

    wait.until(
        ec.presence_of_element_located((By.ID, "my-bookings-page"))
    )

    verified_count = 0

    all_cards = driver.find_elements(
        By.CSS_SELECTOR,
        "div[id*='card-']"
    )

    for card in all_cards:
        try:
            when_paragraph = card.find_element(
                By.XPATH,
                ".//p[strong[text()='When:']]"
            )

            when_text = when_paragraph.text

            if (
                ("Tue" in when_text or "Thu" in when_text)
                and "6:00 PM" in when_text
            ):
                class_name = card.find_element(
                    By.TAG_NAME,
                    "h3"
                ).text

                print(f"Verified: {class_name}")
                verified_count += 1

        except NoSuchElementException:
            pass

    print("\n--- VERIFICATION RESULT ---")
    print(f"Expected: {total_booked} bookings")
    print(f"Found: {verified_count} bookings")

    if total_booked == verified_count:
        print("SUCCESS: All bookings verified!")
    else:
        print(
            f"MISMATCH: Missing {total_booked - verified_count} bookings"
        )


retry(
    get_my_bookings,
    description="Verifying bookings"
)
