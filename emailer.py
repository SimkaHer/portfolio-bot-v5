import os
import smtplib
from email.mime.text import MIMEText


def send_report(text):

    sender = os.environ["GMAIL_USER"]
    password = os.environ["GMAIL_PASSWORD"]

    receiver = sender

    msg = MIMEText(text)

    msg["Subject"] = "Daily Portfolio Report"
    msg["From"] = sender
    msg["To"] = receiver

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender, password)

    server.sendmail(
        sender,
        receiver,
        msg.as_string()
    )

    server.quit()

    print("Email sent")