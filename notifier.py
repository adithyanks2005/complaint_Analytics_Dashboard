"""
Notifier module for Complaint Analytics Dashboard
Handles email (Gmail SMTP) and SMS (Twilio) notifications with defensive fallbacks.
"""
from __future__ import annotations

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Optional

from config import get_config
from logger_util import log_action, log_error, log_warning
from utils import is_valid_email, is_valid_phone


def send_email(to_email: str, subject: str, html_content: str, text_content: Optional[str] = None) -> bool:
    """Send email via Gmail SMTP using app password."""
    cfg = get_config()
    sender_email = str(cfg.get("GMAIL_SENDER_EMAIL") or os.getenv("GMAIL_SENDER_EMAIL", "")).strip()
    app_password = str(cfg.get("GMAIL_APP_PASSWORD") or os.getenv("GMAIL_APP_PASSWORD", "")).strip()
    smtp_server = str(cfg.get("GMAIL_SMTP_SERVER") or "smtp.gmail.com").strip()
    smtp_port = int(cfg.get("GMAIL_SMTP_PORT") or 587)

    if not sender_email or not app_password:
        raise ValueError("Gmail credentials (GMAIL_SENDER_EMAIL, GMAIL_APP_PASSWORD) not configured.")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"Complaint Portal <{sender_email}>"
    msg["To"] = to_email

    plain = text_content or html_content.replace("<br>", "\n").replace("<b>", "").replace("</b>", "")
    msg.attach(MIMEText(plain, "plain", "utf-8"))
    msg.attach(MIMEText(html_content, "html", "utf-8"))

    with smtplib.SMTP(smtp_server, smtp_port, timeout=10) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, [to_email], msg.as_string())

    log_action("EMAIL_SENT", {"recipient": to_email, "subject": subject})
    return True


def send_sms(to_phone: str, message: str) -> bool:
    """Send SMS notification using Twilio."""
    cfg = get_config()
    account_sid = str(cfg.get("TWILIO_ACCOUNT_SID") or os.getenv("TWILIO_ACCOUNT_SID", "")).strip()
    auth_token = str(cfg.get("TWILIO_AUTH_TOKEN") or os.getenv("TWILIO_AUTH_TOKEN", "")).strip()
    from_number = str(cfg.get("TWILIO_PHONE_NUMBER") or os.getenv("TWILIO_FROM_NUMBER", "")).strip()

    if not account_sid or not auth_token or not from_number:
        raise ValueError("Twilio credentials (ACCOUNT_SID, AUTH_TOKEN, PHONE_NUMBER) not configured.")

    try:
        from twilio.rest import Client
    except ImportError as e:
        raise RuntimeError("Twilio library is not installed.") from e

    client = Client(account_sid, auth_token)
    # Ensure phone number has international prefix if missing
    clean_phone = to_phone.strip()
    if not clean_phone.startswith("+"):
        if len(clean_phone) == 10:
            clean_phone = f"+91{clean_phone}"
        else:
            clean_phone = f"+{clean_phone}"

    msg = client.messages.create(
        body=message,
        from_=from_number,
        to=clean_phone
    )
    log_action("SMS_SENT", {"recipient": clean_phone, "sid": msg.sid})
    return True


def notify(contact: str, subject: str, message: str) -> bool:
    """
    Main notification dispatcher. Routes to email or SMS based on contact format.
    """
    contact = (contact or "").strip()
    if not contact:
        return False

    if "@" in contact and is_valid_email(contact):
        return send_email(contact, subject, message)
    elif is_valid_phone(contact):
        # Plain text stripped of HTML tags for SMS
        sms_text = message.replace("<br>", "\n").replace("<b>", "").replace("</b>", "")
        return send_sms(contact, sms_text)
    else:
        log_warning(f"Invalid contact format provided for notification: {contact}")
        return False
