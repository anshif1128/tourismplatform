from flask import Blueprint
from routes.auth import auth_bp
from routes.destinations import destinations_bp
from routes.itineraries import itineraries_bp
from routes.guides import guides_bp
from routes.vendors import vendors_bp
from routes.products import products_bp
from routes.bookings import bookings_bp
from routes.reviews import reviews_bp
from routes.transport import transport_bp
from routes.chatbot import chatbot_bp
from routes.analytics import analytics_bp
from routes.blockchain import blockchain_bp
from routes.health import health_bp

api_bp = Blueprint('api', __name__)

# Register all route blueprints with appropriate prefixes
api_bp.register_blueprint(health_bp)
api_bp.register_blueprint(auth_bp, url_prefix='/auth')
api_bp.register_blueprint(destinations_bp)
api_bp.register_blueprint(itineraries_bp)
api_bp.register_blueprint(guides_bp)
api_bp.register_blueprint(vendors_bp)
api_bp.register_blueprint(products_bp)
api_bp.register_blueprint(bookings_bp)
api_bp.register_blueprint(reviews_bp)
api_bp.register_blueprint(transport_bp)
api_bp.register_blueprint(chatbot_bp)
api_bp.register_blueprint(analytics_bp)
api_bp.register_blueprint(blockchain_bp)
