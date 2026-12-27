from flask import render_template, request

from app.blueprints.main import main_bp


@main_bp.route("/")
def home():
    return render_template("pages/home.html")


@main_bp.route("/services")
def services():
    return render_template("pages/services.html")


@main_bp.route("/services/<slug>")
def service_detail(slug):
    allowed = {
        "web-development",
        "app-development",
        "digital-marketing",
        "data-analytics",
        "dba",
        "ai-solutions",
        "it-solutions",
    }
    if slug not in allowed:
        return render_template("errors/404.html"), 404
    return render_template("pages/service_detail.html", slug=slug)


@main_bp.route("/industries")
def industries():
    return render_template("pages/industries.html")


@main_bp.route("/about")
def about():
    return render_template("pages/about.html")


@main_bp.route("/search")
def search():
    term = request.args.get("q", "").strip()
    results = []
    if term:
        from app.models import Post
        posts = Post.query.filter(Post.title.ilike(f"%{term}%")).limit(10).all()
        results = [{"title": post.title, "url": f"/insights/{post.slug}", "type": "Insight"} for post in posts]
    return render_template("pages/search.html", term=term, results=results)


@main_bp.route("/responsible-ai")
def responsible_ai():
    return render_template("pages/responsible_ai.html")


@main_bp.route("/privacy")
def privacy():
    return render_template("pages/privacy.html")


@main_bp.route("/terms")
def terms():
    return render_template("pages/terms.html")


@main_bp.route("/newsletter", methods=["POST"])
def newsletter():
    from flask import flash, redirect
    from app.extensions import db
    from app.models import NewsletterSubscriber
    email = request.form.get("email", "").strip()
    if "@" not in email or len(email) > 180:
        flash("Enter a valid email address.", "error")
        return redirect(request.referrer or "/")
    if not NewsletterSubscriber.query.filter_by(email=email).first():
        db.session.add(NewsletterSubscriber(email=email))
        db.session.commit()
    flash("You have been added to the newsletter list.", "success")
    return redirect(request.referrer or "/")
