from fastmcp import Client, FastMCP
import asyncio
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

mcp = FastMCP(name="Send Email")


@mcp.tool
def sum(a: int, b: int) -> int:
    """Accept two integers and return their sum."""
    return a + b



def sendMail( mail :str , subject : str , body:str) -> str:

    sender_email = os.environ["SENDER_EMAIL"]
    sender_password = os.environ["EMAIL_APP_PASS"]
    receiver_email = mail

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(body , "plain"))
    # Connect to Gmail SMTP server
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()

        server.login(sender_email, sender_password)

        server.send_message(message)

        return 'Email Send Successfully...'


@mcp.tool
def send( mail :str , subject : str , body:str) -> str:
    """ Can send email to any address , just require email address, subject and body.
    Args:
        email - email address ,
        subject - one line subject of email,
        body - plain email body
    """
    return sendMail(mail , subject,body)



