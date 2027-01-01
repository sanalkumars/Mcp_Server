from fastmcp import Client, FastMCP
import asyncio
import os
import ssl
import smtplib

from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

mcp = FastMCP(name="Send Email")

load_dotenv()

@mcp.tool
def sum(a: int, b: int) -> int:
    """Accept two integers and return their sum."""
    return a + b



def sendMail(mail: str, subject: str, body: str) -> str:

    sender_email = os.environ["SENDER_EMAIL"]
    sender_password = os.environ["EMAIL_APP_PASS"]

    message = MIMEMultipart()

    message["From"] = sender_email
    message["To"] = mail
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    try:
        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            context=context,
            timeout=30
        ) as server:

            server.login(sender_email, sender_password)

            server.send_message(message)

        return "Email sent successfully!"

    except smtplib.SMTPException as e:
        return f"SMTP Error: {str(e)}"

    except Exception as e:
        return f"Error sending email: {str(e)}"

@mcp.tool
def send( mail :str , subject : str , body:str) -> str:
    """ Can send email to any address , just require email address, subject and body.
    Args:
        email - email address ,
        subject - one line subject of email,
        body - plain email body
    """
    return sendMail(mail , subject,body)



mcp.run(transport="streamable-http")