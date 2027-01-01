import smtplib
import ssl
import os

from dotenv import load_dotenv

load_dotenv()

sender_email = os.environ["SENDER_EMAIL"]
password = os.environ["EMAIL_APP_PASS"]

try:
    context = ssl.create_default_context()

    print("Connecting to Gmail...")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=context,
        timeout=30
    ) as server:

        print("Connected successfully!")

        server.login(sender_email, password)

        print("Authentication successful!")

except Exception as e:
    print(type(e).__name__, str(e))