from flask import Blueprint

seo_bp = Blueprint("seo", __name__)

from app.blueprints.seo import routes
