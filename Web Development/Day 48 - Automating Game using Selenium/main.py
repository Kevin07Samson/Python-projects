
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Set up Chrome
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

# Open Cookie Clicker
driver.get("https://ozh.github.io/cookieclicker/")

time.sleep(3)

# Select English
language = driver.find_element(By.ID, "langSelect-EN")
language.click()

time.sleep(3)

# Find the big cookie
cookie = driver.find_element(By.ID, "bigCookie")

# Set timers
wait_time = 5
timeout = time.time() + wait_time
five_min = time.time() + 60 * 5

# Play the game
while True:
    cookie.click()

    # Check the store every 5 seconds
    if time.time() > timeout:

        # Find only unlocked and affordable products
        products = driver.find_elements(
            By.CSS_SELECTOR,
            value="div.product.unlocked.enabled"
        )

        # Buy the most expensive available product
        if products:
            best_product = products[-1]
            best_product.click()
            print(f"Bought: {best_product.get_attribute('id')}")

        # Reset the 5-second timer
        timeout = time.time() + wait_time

    # Stop after 5 minutes
    if time.time() > five_min:
        cookies = driver.find_element(By.ID, "cookies")
        cookies_per_second = driver.find_element(By.ID, "cookiesPerSecond")

        print(f"Final cookies: {cookies.text}")
        print(f"Cookies per second: {cookies_per_second.text}")

        break
