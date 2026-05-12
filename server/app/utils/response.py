"""
Response utility for standardized API responses
"""

from flask import jsonify
from typing import Any, Dict, Optional


def success_response(
    data: Any = None, message: str = "Request successful", status_code: int = 200
) -> tuple:
    """
    Return a standardized success response

    Args:
        data: Response data payload
        message: Success message
        status_code: HTTP status code (default: 200)

    Returns:
        tuple: (jsonified response, status_code)
    """
    response = {"status": "success", "message": message, "data": data}
    return jsonify(response), status_code


def error_response(
    message: str, status_code: int = 400, error_code: Optional[str] = None
) -> tuple:
    """
    Return a standardized error response

    Args:
        message: Error description
        status_code: HTTP status code (default: 400)
        error_code: Optional error code/identifier

    Returns:
        tuple: (jsonified response, status_code)
    """
    response = {"status": "error", "message": message, "error_code": error_code}
    return jsonify(response), status_code


def validation_error_response(errors: Dict[str, str]) -> tuple:
    """
    Return a validation error response

    Args:
        errors: Dictionary of field names and error messages

    Returns:
        tuple: (jsonified response, status_code)
    """
    response = {"status": "error", "message": "Validation failed", "errors": errors}
    return jsonify(response), 422
