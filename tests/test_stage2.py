from app import create_app
from app.extensions import db


def test_home_page_renders():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"VENINS PVT LTD" in response.data
    assert b"Engineering digital systems for" in response.data
    assert b"What we do" in response.data
    assert b"Who we are" in response.data
    assert b"How we deliver" in response.data
    assert b"https://www.youtube.com/" in response.data
    assert b"https://www.instagram.com/" in response.data
    assert b"https://www.linkedin.com/in/venins-solutions-369006459/" in response.data
    assert b"https://twitter.com/" in response.data
    assert b"img/venins-pvt-ltd-logo.jpg" in response.data
    assert b"img/venins-pvt-ltd-icon-512.png" in response.data
    assert b"favicon.ico" in response.data
    assert b"Tiptur, Tumakuru, Karnataka 572201" in response.data
    assert b"bi-geo-alt-fill" in response.data
    assert b"lp-tech-row" not in response.data
    service_titles = (
        b"Web Application Development",
        b"App Development",
        b"Digital Marketing",
        b"Data Analytics",
        b"Database Administration",
    )
    service_positions = [response.data.index(title) for title in service_titles]
    assert service_positions == sorted(service_positions)
    for path in (
        "/static/favicon.ico",
        "/static/img/venins-pvt-ltd-icon-512.png",
        "/static/img/venins-pvt-ltd-logo.jpg",
    ):
        assert client.get(path).status_code == 200


def test_core_content_routes_render():
    app = create_app("testing")
    client = app.test_client()
    for path in (
        "/services",
        "/services/data-analytics",
        "/services/dba",
        "/services/web-development",
        "/services/ai-solutions",
        "/services/it-solutions",
        "/services/app-development",
        "/services/digital-marketing",
        "/industries",
        "/about",
    ):
        response = client.get(path)
        assert response.status_code == 200

    services = client.get("/services").data
    requested_order = (
        b"Web Application Development",
        b"App Development",
        b"Digital Marketing",
        b"Data Analytics",
        b"Database Administration",
    )
    positions = [services.index(name) for name in requested_order]
    assert positions == sorted(positions)


def test_contact_quote_and_careers_routes_render():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    for path in ("/contact", "/quote", "/careers"):
        response = client.get(path)
        assert response.status_code == 200


def test_contact_enquiry_notifies_configured_sales_email(monkeypatch):
    app = create_app("testing")
    app.config["SALES_EMAIL"] = "veninspvtltd@gmail.com"
    with app.app_context():
        db.create_all()

    sent = []
    monkeypatch.setattr(
        "app.blueprints.contact.routes.send_notification",
        lambda subject, body, recipient: sent.append((subject, body, recipient)),
    )
    response = app.test_client().post(
        "/contact",
        data={
            "name": "Test Client",
            "email": "client@example.com",
            "phone": "+1234567890",
            "service": "app-development",
            "message": "Please contact me about app development services.",
            "consent": "y",
        },
    )

    assert response.status_code == 302
    assert len(sent) == 1
    assert sent[0][2] == "veninspvtltd@gmail.com"
    assert "Service: app-development" in sent[0][1]


def test_insights_search_and_legal_routes_render():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    for path in ("/insights", "/search?q=data", "/privacy", "/terms", "/responsible-ai", "/robots.txt", "/sitemap.xml"):
        response = client.get(path)
        assert response.status_code == 200


def test_admin_login_and_protection():
    app = create_app("testing")
    client = app.test_client()
    response = client.get("/admin/")
    assert response.status_code == 302
    assert "/admin/login" in response.headers["Location"]
    response = client.get("/admin/login")
    assert response.status_code == 200


def test_ai_chat_graceful_fallback():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    response = client.post("/api/chat", json={"message": "Tell me about AI solutions"})
    assert response.status_code == 200
    assert b"AI Solutions" in response.data
