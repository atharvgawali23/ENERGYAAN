"""
User Service - Handles business logic for user authentication and management
"""

from typing import Dict, Tuple, Any, Optional
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from app.utils.validators import validate_user_credentials, sanitize_string
from app.utils.logger import get_logger

logger = get_logger(__name__)


class UserService:
    """Service for handling user operations"""

    @staticmethod
    def register_user(
        data: Dict[str, Any], User: Any, db: Any
    ) -> Tuple[bool, Dict[str, Any]]:
        """
        Register a new user

        Args:
            data: Dictionary with username and password
            User: User model class
            db: Database instance

        Returns:
            Tuple of (success, response_dict)
        """
        try:
            logger.info("Attempting user registration")

            # Validate credentials
            is_valid, errors = validate_user_credentials(data)
            if not is_valid:
                logger.warning(f"Registration validation failed: {errors}")
                return False, {"errors": errors}

            # Sanitize username
            username = sanitize_string(data["username"], max_length=50)
            password = data["password"]

            # Check if user already exists
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                logger.warning(
                    f"Registration failed: Username '{username}' already exists"
                )
                return False, {"error": "Username already exists"}

            # Hash password
            hashed_password = generate_password_hash(password)

            # Create new user
            new_user = User(username=username, password=hashed_password)
            db.session.add(new_user)
            db.session.commit()

            access_token = create_access_token(identity=new_user.username)

            logger.info(f"User registered successfully: {username}")
            return True, {
                "message": "User registered successfully",
                "username": username,
                "user_id": new_user.id,
                "access_token": access_token,
            }

        except Exception as e:
            logger.error(f"Error during user registration: {str(e)}", exc_info=True)
            db.session.rollback()
            return False, {"error": "Registration failed. Please try again."}

    @staticmethod
    def login_user(data: Dict[str, Any], User: Any) -> Tuple[bool, Dict[str, Any]]:
        """
        Authenticate user and generate JWT token

        Args:
            data: Dictionary with username and password
            User: User model class

        Returns:
            Tuple of (success, response_dict)
        """
        try:
            logger.info("Attempting user login")

            # Validate credentials
            is_valid, errors = validate_user_credentials(data)
            if not is_valid:
                logger.warning(f"Login validation failed: {errors}")
                return False, {"errors": errors}

            # Sanitize username
            username = sanitize_string(data["username"], max_length=50)
            password = data["password"]

            # Find user
            user = User.query.filter_by(username=username).first()

            # Verify credentials
            if not user or not check_password_hash(user.password, password):
                logger.warning(
                    f"Login failed: Invalid credentials for username '{username}'"
                )
                return False, {"error": "Invalid username or password"}

            # Create JWT token
            access_token = create_access_token(identity=user.username)

            logger.info(f"User logged in successfully: {username}")
            return True, {
                "message": "Login successful",
                "access_token": access_token,
                "username": user.username,
                "user_id": user.id,
            }

        except Exception as e:
            logger.error(f"Error during user login: {str(e)}", exc_info=True)
            return False, {"error": "Login failed. Please try again."}

    @staticmethod
    def get_user_by_username(username: str, User: Any) -> Optional[Any]:
        """
        Get user by username

        Args:
            username: Username to search for
            User: User model class

        Returns:
            User object or None
        """
        try:
            username = sanitize_string(username, max_length=50)
            user = User.query.filter_by(username=username).first()
            return user

        except Exception as e:
            logger.error(f"Error retrieving user: {str(e)}")
            return None
