from flask import Blueprint

careers_bp = Blueprint("careers", __name__)

from app.blueprints.careers import routes
