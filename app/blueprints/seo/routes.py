from flask import Response, render_template

from app.blueprints.seo import seo_bp


@seo_bp.route("/sitemap.xml")
def sitemap():
    xml = render_template("seo/sitemap.xml")
    return Response(xml, mimetype="application/xml")


@seo_bp.route("/robots.txt")
def robots():
    return Response("User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: /sitemap.xml\n", mimetype="text/plain")
