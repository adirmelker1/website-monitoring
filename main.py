import requests
import smtplib
import os
from dotenv import load_dotenv
import schedule
import time

load_dotenv()
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_email():
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.ehlo()

        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        subject = "Web Is Down :((("
        body = "The Web Is Down :(("

        msg = f"Subject: {subject}\n\n{body}"

        smtp.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, msg)

def monitor_website():
    try:
        response = requests.get("http://16.171.55.54:8080")
        if response.status_code == 200:
            print("Web Running :))")
        else:
            print("Web Is Down :((")
            send_email()
    except Exception as ex:
        print("The Server Is Down :", ex)
        send_email()


schedule.every(5).seconds.do(monitor_website)

while True:
    schedule.run_pending()
    time.sleep(5)