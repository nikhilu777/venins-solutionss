from app import create_app
from app.extensions import db


def test_home_page_renders():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Vidhisara" in response.data
    assert b"Engineering digital systems for" in response.data
    assert b"What we do" in response.data
    assert b"Who we are" in response.data
    assert b"How we deliver" in response.data
    assert b"https://www.youtube.com/" in response.data
    assert b"https://www.instagram.com/" in response.data
    assert b"https://www.linkedin.com/" in response.data
    assert b"https://twitter.com/" in response.data
    assert b"img/vidhisara-logo.png" in response.data
    assert b"img/vidhisara-favicon-512.png" in response.data
    assert b"img/vidhisara-site-icon-512.png" in response.data
    assert b"favicon.ico" in response.data
    assert b"Tiptur, Tumakuru, Karnataka 572201" in response.data
    assert b"bi-geo-alt-fill" in response.data
    assert b"lp-tech-row" not in response.data
    for path in (
        "/static/favicon.ico",
        "/static/img/vidhisara-favicon-512.png",
        "/static/img/vidhisara-site-icon-512.png",
        "/static/img/vidhisara-logo.png",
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
        "/industries",
        "/about",
    ):
        response = client.get(path)
        assert response.status_code == 200


def test_contact_quote_and_careers_routes_render():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
    client = app.test_client()
    for path in ("/contact", "/quote", "/careers"):
        response = client.get(path)
        assert response.status_code == 200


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
