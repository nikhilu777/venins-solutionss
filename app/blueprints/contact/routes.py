import bleach
from flask import flash, redirect, render_template, request

from app.blueprints.contact import contact_bp
from app.extensions import db
from app.forms import ContactForm, QuoteForm
from app.models import ContactMessage, QuoteRequest
from app.services.mail_service import send_notification


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        entry = ContactMessage(
            name=bleach.clean(form.name.data, strip=True),
            email=bleach.clean(form.email.data, strip=True),
            phone=bleach.clean(form.phone.data, strip=True),
            company=bleach.clean(form.company.data or "", strip=True),
            service=bleach.clean(form.service.data, strip=True),
            message=bleach.clean(form.message.data, strip=True),
        )
        db.session.add(entry)
        db.session.commit()
        send_notification("New Vidhisara contact enquiry", entry.message, "[SALES_EMAIL]")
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
        send_notification("New Vidhisara quote request", entry.description, "[SALES_EMAIL]")
        flash("Thank you. Your quote request has been submitted.", "success")
        return redirect("/quote")
    return render_template("pages/quote.html", form=form)
