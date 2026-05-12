"""
EnerGyaan - Energy Prediction & Analytics Platform
Flask application entry point with refactored service-oriented architecture
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from sqlalchemy.dialects.sqlite import JSON
from datetime import datetime
import os

# Import app package modules
from app.config import Config
from app.utils.response import success_response, error_response, validation_error_response
from app.utils.logger import get_logger
from app.services.user_service import UserService
from app.services.prediction_service import PredictionService
from app.services.recommendation_service import RecommendationService

# Initialize logger
logger = get_logger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
CORS(app, resources={r"/api/*": {"origins": "*"}})
db = SQLAlchemy(app)
jwt = JWTManager(app)
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

logger.info("Flask app initialized")


# ============================================================================
# DATABASE MODELS
# ============================================================================

class User(db.Model):
    """User model for authentication"""
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Prediction(db.Model):
    """Prediction history model"""
    __tablename__ = 'prediction'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    model = db.Column(db.String(10), nullable=False)  # 'xgb' or 'lstm'
    input_data = db.Column(JSON)
    prediction = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    # Relationship
    user = db.relationship('User', backref=db.backref('predictions', lazy=True))
    
    def __repr__(self):
        return f'<Prediction {self.id} - {self.model}>'
    
    def to_dict(self):
        """Convert prediction to dictionary"""
        return {
            'id': self.id,
            'model': self.model,
            'input': self.input_data,
            'prediction': self.prediction,
            'timestamp': self.timestamp.isoformat()
        }


# Create all database tables
with app.app_context():
    db.create_all()
    logger.info("Database tables created/verified")


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(400)
def bad_request(error):
    """Handle 400 Bad Request"""
    logger.warning(f"Bad request: {error}")
    return error_response("Bad request", status_code=400)


@app.errorhandler(401)
def unauthorized(error):
    """Handle 401 Unauthorized"""
    logger.warning(f"Unauthorized access attempt")
    return error_response("Unauthorized", status_code=401)


@app.errorhandler(404)
def not_found(error):
    """Handle 404 Not Found"""
    return error_response("Resource not found", status_code=404)


@app.errorhandler(429)
def ratelimit_handler(e):
    """Handle rate limit exceeded"""
    logger.warning(f"Rate limit exceeded: {e}")
    return error_response("Too many requests. Please try again later.", status_code=429)


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 Internal Server Error"""
    logger.error(f"Internal server error: {error}", exc_info=True)
    db.session.rollback()
    return error_response("Internal server error", status_code=500)


# ============================================================================
# AUTHENTICATION ROUTES
# ============================================================================

@app.route('/api/auth/register', methods=['POST'])
@limiter.limit(f"{Config.RATE_LIMIT_REGISTER}/minute")
def register():
    """
    Register a new user
    
    JSON Payload:
        - username: str (3-50 characters, alphanumeric + underscore)
        - password: str (6+ characters)
    """
    try:
        request_data = request.get_json()
        if not request_data:
            return validation_error_response({'body': 'Request body is required'})
        
        # Use UserService for registration
        success, response_data = UserService.register_user(request_data, User, db)
        
        if success:
            return success_response(
                data=response_data,
                message="User registered successfully",
                status_code=201
            )
        else:
            # Check if it's a validation error or general error
            if 'errors' in response_data:
                return validation_error_response(response_data['errors'])
            else:
                return error_response(response_data.get('error', 'Registration failed'), 409)
    
    except Exception as e:
        logger.error(f"Error in registration endpoint: {str(e)}", exc_info=True)
        return error_response("Registration failed", 500)


@app.route('/api/auth/login', methods=['POST'])
@limiter.limit(f"{Config.RATE_LIMIT_LOGIN}/minute")
def login():
    """
    User login and JWT token generation
    
    JSON Payload:
        - username: str
        - password: str
    """
    try:
        request_data = request.get_json()
        if not request_data:
            return validation_error_response({'body': 'Request body is required'})
        
        # Use UserService for login
        success, response_data = UserService.login_user(request_data, User)
        
        if success:
            # Update last login time
            user = User.query.filter_by(username=request_data.get('username')).first()
            if user:
                user.last_login = datetime.utcnow()
                db.session.commit()
            
            return success_response(
                data=response_data,
                message="Login successful",
                status_code=200
            )
        else:
            # Check if it's a validation error
            if 'errors' in response_data:
                return validation_error_response(response_data['errors'])
            else:
                return error_response(response_data.get('error', 'Login failed'), 401)
    
    except Exception as e:
        logger.error(f"Error in login endpoint: {str(e)}", exc_info=True)
        return error_response("Login failed", 500)


# ============================================================================
# PREDICTION ROUTES
# ============================================================================

@app.route('/api/predict/xgb', methods=['POST'])
@jwt_required()
@limiter.limit(f"{Config.RATE_LIMIT_PREDICT}/minute")
def predict_xgb():
    """
    XGBoost energy prediction
    
    Requires: JWT authentication
    JSON Payload:
        - energy_usage_kWh: float (>= 0)
        - temperature: float (-50 to 60)
        - humidity: float (0-100)
        - tariff: float (>= 0)
    """
    try:
        request_data = request.get_json()
        if not request_data:
            return validation_error_response({'body': 'Request body is required'})
        
        # Get current user
        current_user = UserService.get_user_by_username(get_jwt_identity(), User)
        if not current_user:
            return error_response("User not found", 404)
        
        # Use PredictionService for XGBoost prediction
        success, response_data = PredictionService.handle_xgb_prediction(
            request_data,
            current_user.id
        )
        
        if success:
            # Log prediction to database
            PredictionService.log_prediction(
                current_user.id,
                'xgb',
                request_data,
                response_data['predicted_energy'],
                db,
                Prediction
            )
            
            # Generate recommendations
            recommendations = RecommendationService.generate_recommendation(response_data)
            response_data['recommendations'] = recommendations
            
            return success_response(
                data=response_data,
                message="Prediction successful",
                status_code=200
            )
        else:
            # Check error type
            if 'errors' in response_data:
                return validation_error_response(response_data['errors'])
            else:
                return error_response(response_data.get('error', 'Prediction failed'), 400)
    
    except Exception as e:
        logger.error(f"Error in predict_xgb endpoint: {str(e)}", exc_info=True)
        return error_response("Prediction failed", 500)


@app.route('/api/predict/lstm', methods=['POST'])
@jwt_required()
@limiter.limit(f"{Config.RATE_LIMIT_PREDICT}/minute")
def predict_lstm():
    """
    LSTM energy prediction (24-hour time series)
    
    Requires: JWT authentication
    JSON Payload:
        - sequence: list of 24 objects with:
            - energy: float (>= 0)
            - temperature: float (-50 to 60)
            - humidity: float (0-100)
            - tariff: float (>= 0)
    """
    try:
        request_data = request.get_json()
        if not request_data:
            return validation_error_response({'body': 'Request body is required'})
        
        # Get current user
        current_user = UserService.get_user_by_username(get_jwt_identity(), User)
        if not current_user:
            return error_response("User not found", 404)
        
        # Use PredictionService for LSTM prediction
        success, response_data = PredictionService.handle_lstm_prediction(
            request_data,
            current_user.id
        )
        
        if success:
            # Log prediction to database
            # For LSTM, store sequence summary
            input_summary = {
                "sequence_length": 24,
                "average_energy": response_data.get('input_summary', {}).get('average_energy')
            }
            
            PredictionService.log_prediction(
                current_user.id,
                'lstm',
                input_summary,
                response_data['predicted_energy'],
                db,
                Prediction
            )
            
            # Generate recommendations
            recommendations = RecommendationService.generate_recommendation(response_data)
            response_data['recommendations'] = recommendations
            
            return success_response(
                data=response_data,
                message="Prediction successful",
                status_code=200
            )
        else:
            # Check error type
            if 'errors' in response_data:
                return validation_error_response(response_data['errors'])
            else:
                return error_response(response_data.get('error', 'Prediction failed'), 400)
    
    except Exception as e:
        logger.error(f"Error in predict_lstm endpoint: {str(e)}", exc_info=True)
        return error_response("Prediction failed", 500)


# ============================================================================
# HISTORY ROUTES
# ============================================================================

@app.route('/api/history', methods=['GET'])
@jwt_required()
@limiter.limit(f"{Config.RATE_LIMIT_HISTORY}/minute")
def get_history():
    """
    Get user's prediction history
    
    Requires: JWT authentication
    Query Parameters:
        - model: Filter by model type ('xgb' or 'lstm')
        - limit: Maximum records to return (default: 100)
        - offset: Records to skip (for pagination, default: 0)
    """
    try:
        # Get current user
        current_user = UserService.get_user_by_username(get_jwt_identity(), User)
        if not current_user:
            return error_response("User not found", 404)
        
        # Get query parameters
        model_filter = request.args.get('model', None)
        limit = min(int(request.args.get('limit', 100)), 500)  # Max 500
        offset = int(request.args.get('offset', 0))
        
        # Build query
        query = Prediction.query.filter_by(user_id=current_user.id)
        
        # Apply model filter if provided
        if model_filter and model_filter in ['xgb', 'lstm']:
            query = query.filter_by(model=model_filter)
        
        # Get total count
        total_count = query.count()
        
        # Order by timestamp descending and paginate
        predictions = query.order_by(Prediction.timestamp.desc()).limit(limit).offset(offset).all()
        
        # Convert to dictionary
        history = [p.to_dict() for p in predictions]
        
        logger.info(f"Retrieved {len(history)} predictions for user {current_user.id}")
        
        return success_response(
            data={
                "predictions": history,
                "total": total_count,
                "limit": limit,
                "offset": offset
            },
            message="History retrieved successfully"
        )
    
    except ValueError as e:
        logger.warning(f"Invalid query parameters: {str(e)}")
        return validation_error_response({'query_params': 'Invalid query parameters'})
    
    except Exception as e:
        logger.error(f"Error in get_history endpoint: {str(e)}", exc_info=True)
        return error_response("Failed to retrieve history", 500)


# ============================================================================
# HEALTH CHECK ROUTES
# ============================================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Check if API is running"""
    return success_response(
        data={"status": "healthy", "version": Config.API_VERSION},
        message="API is running"
    )


# ============================================================================
# APPLICATION STARTUP
# ============================================================================

if __name__ == '__main__':
    logger.info("Starting EnerGyaan Flask application")
    logger.info(f"Environment: {'Development' if Config.DEBUG else 'Production'}")
    logger.info(f"Database: {Config.SQLALCHEMY_DATABASE_URI}")
    
    # Run Flask app
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=Config.DEBUG
    )
