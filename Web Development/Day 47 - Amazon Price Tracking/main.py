import os
from dotenv import load_dotenv

load_dotenv()

MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")
TO_EMAIL = os.getenv("TO_EMAIL")
URL = "https://www.amazon.in/dp/B00770CBBM"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
}

MSG = """

The Nike Killshot Midnight Sneaker price has dropped below ₹6,000!

Current price: ₹5,596

Go grab it!
"""
import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText

response = requests.get(url=URL,headers=headers)
print(response.status_code)
print(response.url)
#print(response.text[:2000])
#print(response.text)

soup = BeautifulSoup(response.text,'html.parser')
prices = soup.find_all(class_="a-offscreen")

price = prices[2].getText(strip=True)

price = price.replace("₹", "").replace(",", "")

price = float(price)

print(price)
print(type(price))
BUY_PRICE = 6000

if price < BUY_PRICE:
    print("Price is below your target!")
    connection = smtplib.SMTP("smtp.gmail.com",587)
    connection.starttls()
    connection.login(user=MY_EMAIL,password=MY_PASSWORD)
    email = MIMEText(MSG, "plain", "utf-8")
    email["Subject"] = "Nike Price Alert!"
    connection.sendmail(
        from_addr=MY_EMAIL,
        to_addrs=TO_EMAIL,
        msg=email.as_string()
    )
    connection.close()
