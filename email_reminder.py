import os, smtplib, schedule, time
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
SENDER_NAME = os.getenv("SENDER_NAME", "Automated Reminder")
DEFAULT_SUBJECT = os.getenv("DEFAULT_SUBJECT", "Automated Reminder")
RECIPIENTS_FILE = os.getenv("RECIPIENTS_FILE", "recipients.txt")
SEND_TIME = os.getenv("SEND_TIME", "09:00")

def load_recipients():
    try:
        with open(RECIPIENTS_FILE, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except:
        return []

def send_email():
    recipients = load_recipients()
    if not recipients:
        print("No recipients found.")
        return

    msg = MIMEMultipart()
    msg['From'] = f"{SENDER_NAME} <{SENDER_EMAIL}>"
    msg['To'] = ", ".join(recipients)
    msg['Subject'] = f"{DEFAULT_SUBJECT} - {datetime.now().strftime('%d %b %Y')}"
    msg.attach(MIMEText("Hello,\nThis is an automated reminder.\nRegards,\n"+SENDER_NAME,'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, recipients, msg.as_string())
        server.quit()
        print(f"[{datetime.now()}] ✅ Email sent to {recipients}")
    except Exception as e:
        print(f"[{datetime.now()}] ❌ Failed: {e}")

# Schedule daily
schedule.every().day.at(SEND_TIME).do(send_email)

print("Email automation running... Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(5)
