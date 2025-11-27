from flask import Blueprint
bp = Blueprint('api', __name__, url_prefix='/api')
from .routes import register_routes
register_routes(bp)

