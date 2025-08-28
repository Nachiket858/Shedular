from twilio.rest import Client
from dotenv import load_dotenv
from apscheduler.schedulers.blocking import BlockingScheduler
import os

# Load environment variables
load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
from_whatsapp = os.getenv("TWILIO_WHATSAPP_FROM")
to_whatsapp = os.getenv("TWILIO_WHATSAPP_TO")
content_sid = os.getenv("TWILIO_CONTENT_SID")

client = Client(account_sid, auth_token)

def send_whatsapp_message():
    variables = '{"1":"It’s your time to DSA","2":"Open LeetCode 💻"}'
    message = client.messages.create(
        from_=from_whatsapp,
        to=to_whatsapp,
        content_sid=content_sid,
        content_variables=variables
    )
    print("✅ WhatsApp reminder sent:", message.sid)

# ⚠️ Render uses UTC time
# 21:00 IST = 15:30 UTC
scheduler = BlockingScheduler()
scheduler.add_job(send_whatsapp_message, 'cron', hour=15, minute=30)

if __name__ == "__main__":
    print("📅 Scheduler started... will send message daily at 9 PM IST (15:30 UTC on Render)")
    scheduler.start()
