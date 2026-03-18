from fastapi_mail import MessageSchema, MessageType
from .email_config import conf, os
from fastapi import BackgroundTasks
import traceback

FRONTEND_URL = os.getenv("FRONTEND_URL")

async def send_verification_email(email: str, name: str, token: str):
    try:
        verification_link = f"{FRONTEND_URL}/auth/verify-email?token={token}"
        message = MessageSchema(
            subject="Verify your email address",
            recipients=[email],
            template_body={"name": name, "verification_link": verification_link},
            subtype=MessageType.html
        )
        from fastapi_mail import FastMail
        fm = FastMail(conf)
        await fm.send_message(message, template_name="verify_email.html")
        print(f"Verification email sent to {email}")
    except Exception as e:
        print(f"Error sending verification email: {e}")
        print(traceback.format_exc())

async def send_reset_password_email(email: str, name: str, token: str):
    try:
        reset_link = f"{FRONTEND_URL}/auth/reset-password?token={token}"
        message = MessageSchema(
            subject="Reset your password",
            recipients=[email],
            template_body={"name": name, "reset_link": reset_link},
            subtype=MessageType.html
        )
        from fastapi_mail import FastMail
        fm = FastMail(conf)
        await fm.send_message(message, template_name="reset_password.html")
        print(f"Reset password email sent to {email}")
    except Exception as e:
        print(f"Error sending reset password email: {e}")
        print(traceback.format_exc())
