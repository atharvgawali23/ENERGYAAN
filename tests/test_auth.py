"""
Unit tests for authentication functionality
Tests user registration, login, and credential validation
"""

import pytest
import json
from app.config import TestingConfig
from app.utils.validators import validate_user_credentials


def test_validate_user_credentials_valid():
    """Test validation of valid credentials"""
    data = {"username": "testuser", "password": "password123"}
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is True
    assert len(errors) == 0


def test_validate_user_credentials_missing_username():
    """Test validation with missing username"""
    data = {"password": "password123"}
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "username" in errors


def test_validate_user_credentials_missing_password():
    """Test validation with missing password"""
    data = {"username": "testuser"}
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "password" in errors


def test_validate_user_credentials_short_username():
    """Test validation with username too short"""
    data = {"username": "ab", "password": "password123"}  # Less than 3 characters
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "username" in errors


def test_validate_user_credentials_long_username():
    """Test validation with username too long"""
    data = {"username": "a" * 51, "password": "password123"}  # More than 50 characters
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "username" in errors


def test_validate_user_credentials_invalid_username_characters():
    """Test validation with invalid username characters"""
    data = {"username": "test@user!", "password": "password123"}  # Invalid characters
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "username" in errors


def test_validate_user_credentials_short_password():
    """Test validation with password too short"""
    data = {"username": "testuser", "password": "12345"}  # Less than 6 characters
    is_valid, errors = validate_user_credentials(data)
    assert is_valid is False
    assert "password" in errors


@pytest.fixture
def client():
    """Create Flask test client"""
    from main import app, db

    app.config.from_object(TestingConfig)

    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


def test_register_success(client):
    """Test successful user registration"""
    response = client.post(
        "/api/auth/register",
        json={"username": "newuser", "password": "password123"},
        content_type="application/json",
    )

    assert response.status_code == 201
    data = json.loads(response.data)
    assert data["status"] == "success"
    assert data["data"]["username"] == "newuser"


def test_register_duplicate_username(client):
    """Test registration with duplicate username"""
    # First registration
    client.post(
        "/api/auth/register",
        json={"username": "newuser", "password": "password123"},
        content_type="application/json",
    )

    # Second registration with same username
    response = client.post(
        "/api/auth/register",
        json={"username": "newuser", "password": "password456"},
        content_type="application/json",
    )

    assert response.status_code == 409
    data = json.loads(response.data)
    assert data["status"] == "error"
    assert (
        "already exists" in data["message"].lower()
        or "duplicate" in data.get("error", "").lower()
    )


def test_register_invalid_credentials(client):
    """Test registration with invalid credentials"""
    response = client.post(
        "/api/auth/register",
        json={"username": "ab", "password": "123"},  # Too short  # Too short
        content_type="application/json",
    )

    assert response.status_code == 422
    data = json.loads(response.data)
    assert data["status"] == "error"
    assert "errors" in data


def test_login_success(client):
    """Test successful user login"""
    # Register first
    client.post(
        "/api/auth/register",
        json={"username": "testuser", "password": "password123"},
        content_type="application/json",
    )

    # Login
    response = client.post(
        "/api/auth/login",
        json={"username": "testuser", "password": "password123"},
        content_type="application/json",
    )

    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["status"] == "success"
    assert "access_token" in data["data"]


def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    # Register first
    client.post(
        "/api/auth/register",
        json={"username": "testuser", "password": "password123"},
        content_type="application/json",
    )

    # Try to login with wrong password
    response = client.post(
        "/api/auth/login",
        json={"username": "testuser", "password": "wrongpassword"},
        content_type="application/json",
    )

    assert response.status_code == 401
    data = json.loads(response.data)
    assert data["status"] == "error"


def test_login_nonexistent_user(client):
    """Test login with nonexistent user"""
    response = client.post(
        "/api/auth/login",
        json={"username": "nonexistent", "password": "password123"},
        content_type="application/json",
    )

    assert response.status_code == 401
    data = json.loads(response.data)
    assert data["status"] == "error"
