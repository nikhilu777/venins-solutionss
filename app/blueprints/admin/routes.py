import csv
import os
from io import StringIO

from flask import current_app, redirect, render_template, request, send_from_directory
from flask_login import login_required, login_user, logout_user
from werkzeug.security import check_password_hash

from app.blueprints.admin import admin_bp
from app.extensions import db
from app.models import User, ContactMessage, QuoteRequest, JobApplication, Post, Job, Testimonial


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        user = User.query.filter_by(email=request.form.get("email", "").lower()).first()
        if user and user.check_password(request.form.get("password", "")):
            login_user(user)
            return redirect("/admin/")
        error = "Invalid email or password."
    return render_template("admin/login.html", error=error)


@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/admin/login")


@admin_bp.route("/")
@login_required
def dashboard():
    counts = {
        "enquiries": ContactMessage.query.count(),
        "quotes": QuoteRequest.query.count(),
        "applications": JobApplication.query.count(),
        "posts": Post.query.count(),
    }
    return render_template("admin/dashboard.html", counts=counts)


@admin_bp.route("/enquiries")
@login_required
def enquiries():
    status = request.args.get("status")
    query = ContactMessage.query
    if status:
        query = query.filter_by(status=status)
    return render_template("admin/enquiries.html", items=query.order_by(ContactMessage.created_at.desc()).all())


@admin_bp.route("/quotes")
@login_required
def quotes():
    status = request.args.get("status")
    query = QuoteRequest.query
    if status:
        query = query.filter_by(status=status)
    return render_template("admin/quotes.html", items=query.order_by(QuoteRequest.created_at.desc()).all())


@admin_bp.route("/applications")
@login_required
def applications():
    status = request.args.get("status")
    query = JobApplication.query
    if status:
        query = query.filter_by(status=status)
    return render_template("admin/applications.html", items=query.order_by(JobApplication.created_at.desc()).all())


@admin_bp.route("/posts")
@login_required
def posts():
    return render_template("admin/posts.html", items=Post.query.order_by(Post.id.desc()).all())


@admin_bp.route("/jobs")
@login_required
def jobs():
    return render_template("admin/jobs.html", items=Job.query.order_by(Job.id.desc()).all())


@admin_bp.route("/testimonials")
@login_required
def testimonials():
    return render_template("admin/testimonials.html", items=Testimonial.query.all())


@admin_bp.route("/export/<kind>.csv")
@login_required
def export_csv(kind):
    output = StringIO()
    writer = csv.writer(output)
    if kind == "enquiries":
        writer.writerow(["Name", "Email", "Phone", "Company", "Service", "Message", "Status"])
        for item in ContactMessage.query.all():
            writer.writerow([item.name, item.email, item.phone, item.company, item.service, item.message, item.status])
    elif kind == "quotes":
        writer.writerow(["Name", "Email", "Phone", "Service", "Project Type", "Budget", "Timeline", "Description", "Status"])
        for item in QuoteRequest.query.all():
            writer.writerow([item.name, item.email, item.phone, item.service, item.project_type, item.budget, item.timeline, item.description, item.status])
    elif kind == "applications":
        writer.writerow(["Name", "Email", "Phone", "Experience", "Note", "Status"])
        for item in JobApplication.query.all():
            writer.writerow([item.name, item.email, item.phone, "", item.note, item.status])
    else:
        writer.writerow(["Unknown export"])
    return current_app.response_class(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": f"attachment; filename={kind}.csv"})


@admin_bp.route("/resume/<filename>")
@login_required
def resume(filename):
    upload_dir = os.path.abspath(os.getenv("UPLOAD_FOLDER", "uploads"))
    return send_from_directory(upload_dir, filename, as_attachment=True)
