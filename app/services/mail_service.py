from flask import current_app
from flask_mail import Message

from app.extensions import mail


def send_notification(subject: str, body: str, recipient: str) -> None:
    message = Message(subject=subject, recipients=[recipient], body=body)
    mail.send(message)
