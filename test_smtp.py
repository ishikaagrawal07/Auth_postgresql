import asyncio
import os
from dotenv import load_dotenv
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from pathlib import Path

# Load env directly
load_dotenv()

template_folder = Path(__file__).parent / "src" / "templates" / "email"
print(f"Checking template folder: {template_folder}")
print(f"Exists? {template_folder.exists()}")

conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_FROM=os.getenv("MAIL_FROM"),
    MAIL_PORT=int(os.getenv("MAIL_PORT", 587)),
    MAIL_SERVER=os.getenv("MAIL_SERVER", "smtp.gmail.com"),
    MAIL_STARTTLS=os.getenv("MAIL_STARTTLS") == "True",
    MAIL_SSL_TLS=os.getenv("MAIL_SSL_TLS") == "True",
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
    TEMPLATE_FOLDER=template_folder
)

async def test_email_with_template():
    print(f"Testing with User: {conf.MAIL_USERNAME}")
    print(f"Server: {conf.MAIL_SERVER}:{conf.MAIL_PORT}")
    
    # Use the same recipient as the user's failed test to be sure
    recipient = "ishika.officialmail@gmail.com"
    
    message = MessageSchema(
        subject="Verify your email address (Test)",
        recipients=[recipient],
        template_body={"name": "Tester", "verification_link": "http://example.com/verify?token=test"},
        subtype=MessageType.html
    )
    
    fm = FastMail(conf)
    try:
        # Note: testing sending WITH template
        await fm.send_message(message, template_name="verify_email.html")
        print("SUCCESS: HTML Template Email sent!")
    except Exception as e:
        print(f"FAILURE: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_email_with_template())
