import smtplib
from collections.abc import Sequence

from flask import current_app
from flask_mail import Message

from app.extensions import mail


class NotificationDeliveryError(RuntimeError):
    pass


def send_notification(
    subject: str,
    body: str,
    recipient: str,
    attachments: Sequence[tuple[str, str, bytes]] = (),
) -> None:
    message = Message(subject=subject, recipients=[recipient], body=body)
    for filename, content_type, data in attachments:
        message.attach(filename, content_type, data)
    try:
        mail.send(message)
    except (smtplib.SMTPException, OSError) as exc:
        current_app.logger.exception("Unable to deliver email notification")
        raise NotificationDeliveryError("Email notification could not be delivered") from exc
