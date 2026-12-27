import bleach
from flask import current_app, flash, redirect, render_template, request

from app.blueprints.contact import contact_bp
from app.extensions import db
from app.forms import ContactForm, QuoteForm
from app.models import ContactMessage, QuoteRequest
from app.services.mail_service import NotificationDeliveryError, send_notification


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        entry = ContactMessage(
            name=bleach.clean(form.name.data, strip=True),
            email=bleach.clean(form.email.data, strip=True),
            phone=bleach.clean(form.phone.data, strip=True),
            company="",
            service=bleach.clean(form.service.data, strip=True),
            message=bleach.clean(form.message.data, strip=True),
        )
        db.session.add(entry)
        db.session.commit()
        body = (
            f"Name: {entry.name}\n"
            f"Email: {entry.email}\n"
            f"Phone: {entry.phone}\n"
            f"Service: {entry.service}\n\n"
            f"Message:\n{entry.message}"
        )
        try:
            send_notification("New VENINS PVT LTD contact enquiry", body, current_app.config["SALES_EMAIL"])
        except NotificationDeliveryError:
            flash(
                f"Your enquiry was saved, but we couldn't email it. Please contact {current_app.config['SALES_EMAIL']}.",
                "error",
            )
        else:
            flash("Thank you. Your enquiry has been received.", "success")
        return redirect("/contact")
    return render_template("pages/contact.html", form=form)


@contact_bp.route("/quote", methods=["GET", "POST"])
def quote():
    form = QuoteForm()
    if form.validate_on_submit():
        entry = QuoteRequest(
            name=bleach.clean(form.name.data, strip=True),
            phone=bleach.clean(form.phone.data, strip=True),
            email=bleach.clean(form.email.data, strip=True),
            service=bleach.clean(form.service.data, strip=True),
            project_type=bleach.clean(form.project_type.data, strip=True),
            budget=bleach.clean(form.budget.data, strip=True),
            timeline=bleach.clean(form.timeline.data, strip=True),
            description=bleach.clean(form.description.data, strip=True),
        )
        db.session.add(entry)
        db.session.commit()
        body = (
            f"Name: {entry.name}\n"
            f"Email: {entry.email}\n"
            f"Phone: {entry.phone}\n"
            f"Service: {entry.service}\n"
            f"Project type: {entry.project_type}\n"
            f"Budget: {entry.budget}\n"
            f"Timeline: {entry.timeline}\n\n"
            f"Project description:\n{entry.description}"
        )
        try:
            send_notification("New VENINS PVT LTD quote request", body, current_app.config["SALES_EMAIL"])
        except NotificationDeliveryError:
            flash(
                f"Your quote request was saved, but we couldn't email it. Please contact {current_app.config['SALES_EMAIL']}.",
                "error",
            )
        else:
            flash("Thank you. Your quote request has been submitted.", "success")
        return redirect("/quote")
    return render_template("pages/quote.html", form=form)
