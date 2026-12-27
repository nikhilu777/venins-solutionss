import click
from datetime import datetime
from flask.cli import with_appcontext

from app.extensions import db
from app.models import User, Service, Industry, Category, Post, Job, Testimonial, FAQ


def register_cli(app):
    @app.cli.command("create-admin")
    @click.option("--email", prompt=True)
    @click.option("--name", default="Administrator")
    @click.password_option()
    @with_appcontext
    def create_admin(email: str, name: str, password: str) -> None:
        user = User.query.filter_by(email=email.lower()).first()
        if user:
            click.echo("An administrator with that email already exists.")
            return
        user = User(name=name, email=email.lower())
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo("Administrator created.")

    @app.cli.command("seed")
    @with_appcontext
    def seed() -> None:
        services = [
            ("data-analytics", "Data Analytics", "Dashboards, BI and data engineering.", "bi-bar-chart-line"),
            ("dba", "Database Administration", "Database operations, tuning and reliability.", "bi-server"),
            ("web-development", "Web Application Development", "Custom web applications and APIs.", "bi-window-stack"),
            ("ai-solutions", "AI Solutions", "Assistants, document search and automation.", "bi-stars"),
            ("it-solutions", "IT Software Solutions", "Architecture and cloud consulting.", "bi-cloud-check"),
        ]
        for order, (slug, title, summary, icon) in enumerate(services):
            if not Service.query.filter_by(slug=slug).first():
                db.session.add(Service(slug=slug, title=title, summary=summary, body=summary, icon=icon, sort_order=order))

        industries = [
            ("banking-finance", "Banking and Finance", "Controlled reporting and resilient platforms."),
            ("healthcare", "Healthcare", "Secure and interoperable information platforms."),
            ("retail", "Retail", "Connected commerce and inventory visibility."),
            ("manufacturing", "Manufacturing", "Operational data and dependable reporting."),
            ("education", "Education", "Accessible platforms and student systems."),
            ("telecom", "Telecom", "High-availability platforms and network data."),
        ]
        for slug, title, summary in industries:
            if not Industry.query.filter_by(slug=slug).first():
                db.session.add(Industry(slug=slug, title=title, summary=summary))

        categories = {}
        for name in ("Data", "DBA", "Web", "AI", "Company News"):
            category = Category.query.filter_by(name=name).first()
            if not category:
                category = Category(name=name)
                db.session.add(category)
                db.session.flush()
            categories[name] = category

        posts = [
            ("governed-data-platforms", "Building Governed Data Platforms", "A practical overview of governance, quality and reporting.", "Data"),
            ("database-health-check", "A Practical Database Health Check", "Key areas to review across availability, performance and recovery.", "DBA"),
            ("maintainable-web-modernization", "Planning Maintainable Web Modernization", "How to approach modernization without disrupting operations.", "Web"),
            ("enterprise-ai-assistants", "Enterprise AI Assistants with Grounding", "A grounded approach to useful and responsible AI assistants.", "AI"),
        ]
        for slug, title, excerpt, category_name in posts:
            if not Post.query.filter_by(slug=slug).first():
                db.session.add(Post(
                    slug=slug,
                    title=title,
                    excerpt=excerpt,
                    body=f"<h2>Overview</h2><p>{excerpt}</p><h2>Key considerations</h2><p>Use clear requirements, appropriate controls and observable outcomes to guide delivery.</p>",
                    author="VENINS PVT LTD",
                    published_at=datetime.utcnow(),
                    status="published",
                    category=categories[category_name],
                ))

        if not Job.query.filter_by(slug="senior-python-engineer").first():
            db.session.add(Job(
                slug="senior-python-engineer",
                title="Senior Python Engineer",
                location="[LOCATION]",
                type="Full-time",
                experience="[EXPERIENCE]",
                description="<p>Design and deliver maintainable enterprise applications using Python and related technologies.</p>",
                status="open",
            ))

        if not Testimonial.query.first():
            db.session.add(Testimonial(
                quote="[CLIENT_TESTIMONIAL_PLACEHOLDER]",
                person="[CLIENT_NAME]",
                role="[CLIENT_ROLE]",
                is_placeholder=True,
            ))
        db.session.commit()
        click.echo("Seed data created.")
