
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from time import sleep

TINDOG_URL = "https://app.100daysofpython.dev/services/tindog/u/your-personal-id"
FACEBARK_EMAIL = "any-email@example.com"
FACEBARK_PASSWORD = "anything"

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get(TINDOG_URL)

# Step 1 — open the login modal and click Facebark
sleep(3)

login_button = wait.until(
    ec.element_to_be_clickable(
        (By.XPATH, "//*[contains(normalize-space(), 'Log in')]")
    )
)
login_button.click()

sleep(1)

facebark_button = wait.until(
    ec.element_to_be_clickable((By.CLASS_NAME, "btn-facebark"))
)
facebark_button.click()

# Step 2 — Facebark login in popup
sleep(2)

base_window = driver.window_handles[0]
facebark_window = driver.window_handles[1]

driver.switch_to.window(facebark_window)
print(driver.title)

email = wait.until(ec.presence_of_element_located((By.ID, "email")))
password = driver.find_element(By.ID, "pass")

email.send_keys(FACEBARK_EMAIL)
password.send_keys(FACEBARK_PASSWORD)
password.send_keys(Keys.ENTER)

driver.switch_to.window(base_window)
print(driver.title)

# Step 3 — dismiss the three popups
sleep(3)

wait.until(
    ec.element_to_be_clickable((By.XPATH, '//button[text()="Allow"]'))
).click()

sleep(1)

wait.until(
    ec.element_to_be_clickable((By.XPATH, '//button[text()="Not interested"]'))
).click()

sleep(1)

wait.until(
    ec.element_to_be_clickable((By.XPATH, '//button[text()="I Accept"]'))
).click()

# Step 4 — like all 20 dogs
for n in range(20):
    sleep(1)

    try:
        like_button = driver.find_element(By.CLASS_NAME, "btn-like")
        like_button.click()

    except ElementClickInterceptedException:
        try:
            driver.find_element(By.CSS_SELECTOR, ".match-popup a").click()
        except NoSuchElementException:
            sleep(2)

    except NoSuchElementException:
        sleep(2)

driver.quit()
