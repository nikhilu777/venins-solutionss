import os
import uuid

import bleach
from flask import flash, redirect, render_template, request
from werkzeug.utils import secure_filename

from app.blueprints.careers import careers_bp
from app.extensions import db
from app.models import Job, JobApplication

ALLOWED_RESUME_EXTENSIONS = {".pdf", ".doc", ".docx"}


@careers_bp.route("/careers")
def careers():
    jobs = Job.query.filter_by(status="open").all()
    return render_template("pages/careers.html", jobs=jobs)


@careers_bp.route("/careers/<slug>", methods=["GET", "POST"])
def career_detail(slug):
    job = Job.query.filter_by(slug=slug, status="open").first()
    if not job:
        return render_template("errors/404.html"), 404
    if request.method == "POST":
        name = bleach.clean(request.form.get("name", "").strip(), strip=True)
        email = bleach.clean(request.form.get("email", "").strip(), strip=True)
        phone = bleach.clean(request.form.get("phone", "").strip(), strip=True)
        experience = bleach.clean(request.form.get("experience", "").strip(), strip=True)
        note = bleach.clean(request.form.get("note", "").strip(), strip=True)
        resume = request.files.get("resume")
        if not all([name, email, phone, experience]) or not resume or not resume.filename:
            flash("Please complete all required fields and attach a resume.", "error")
            return render_template("pages/career_detail.html", job=job)
        ext = os.path.splitext(secure_filename(resume.filename))[1].lower()
        if ext not in ALLOWED_RESUME_EXTENSIONS:
            flash("Resume must be PDF, DOC or DOCX.", "error")
            return render_template("pages/career_detail.html", job=job)
        filename = f"{uuid.uuid4().hex}{ext}"
        upload_dir = os.path.abspath(os.getenv("UPLOAD_FOLDER", "uploads"))
        os.makedirs(upload_dir, exist_ok=True)
        resume.save(os.path.join(upload_dir, filename))
        application = JobApplication(job_id=job.id, name=name, email=email, phone=phone, resume_path=filename, note=note)
        db.session.add(application)
        db.session.commit()
        flash("Thank you. Your application has been received.", "success")
        return redirect(f"/careers/{slug}")
    return render_template("pages/career_detail.html", job=job)
