"""
Input validation utilities for EnerGyaan
"""

import re
from typing import Dict, Tuple, List, Any
from app.utils.logger import get_logger

logger = get_logger(__name__)


class ValidationError(Exception):
    """Custom exception for validation errors"""

    pass


def validate_energy_input(data: Dict[str, Any]) -> Tuple[bool, Dict[str, str]]:
    """
    Validate energy prediction input for XGBoost model

    Args:
        data: Input data dictionary

    Returns:
        Tuple of (is_valid, errors_dict)
    """
    errors = {}
    required_fields = ["energy_usage_kWh", "temperature", "humidity", "tariff"]

    # Check required fields
    for field in required_fields:
        if field not in data:
            errors[field] = f"Missing required field: {field}"

    if errors:
        return False, errors

    # Validate field types and ranges
    try:
        energy = float(data["energy_usage_kWh"])
        temperature = float(data["temperature"])
        humidity = float(data["humidity"])
        tariff = float(data["tariff"])

        # Validate ranges
        if energy < 0:
            errors["energy_usage_kWh"] = "Energy usage must be non-negative"

        if temperature < -50 or temperature > 60:
            errors["temperature"] = "Temperature must be between -50°C and 60°C"

        if humidity < 0 or humidity > 100:
            errors["humidity"] = "Humidity must be between 0% and 100%"

        if tariff < 0:
            errors["tariff"] = "Tariff must be non-negative"

    except (ValueError, TypeError) as e:
        logger.warning(f"Type conversion error in validate_energy_input: {str(e)}")
        errors["data_type"] = "All fields must be numeric values"

    return len(errors) == 0, errors


def validate_lstm_sequence(data: Dict[str, Any]) -> Tuple[bool, Dict[str, str]]:
    """
    Validate LSTM sequence input

    Args:
        data: Input data dictionary with 'sequence' key

    Returns:
        Tuple of (is_valid, errors_dict)
    """
    errors = {}

    # Check if sequence exists
    if "sequence" not in data:
        return False, {"sequence": "Missing required field: sequence"}

    sequence = data["sequence"]

    # Check if sequence is a list
    if not isinstance(sequence, list):
        return False, {"sequence": "Sequence must be a list"}

    # Check sequence length (must be 24 hours)
    if len(sequence) != 24:
        errors["sequence"] = (
            f"Sequence must have exactly 24 entries, got {len(sequence)}"
        )
        return False, errors

    required_fields = ["energy", "temperature", "humidity", "tariff"]

    # Validate each entry
    for i, entry in enumerate(sequence):
        if not isinstance(entry, dict):
            errors[f"sequence[{i}]"] = "Each entry must be a dictionary"
            continue

        # Check required fields in entry
        for field in required_fields:
            if field not in entry:
                errors[f"sequence[{i}].{field}"] = f"Missing required field: {field}"

        # Validate field types and ranges
        try:
            energy = float(entry.get("energy", 0))
            temperature = float(entry.get("temperature", 0))
            humidity = float(entry.get("humidity", 0))
            tariff = float(entry.get("tariff", 0))

            # Validate ranges
            if energy < 0:
                errors[f"sequence[{i}].energy"] = "Energy must be non-negative"

            if temperature < -50 or temperature > 60:
                errors[f"sequence[{i}].temperature"] = (
                    "Temperature must be between -50°C and 60°C"
                )

            if humidity < 0 or humidity > 100:
                errors[f"sequence[{i}].humidity"] = (
                    "Humidity must be between 0% and 100%"
                )

            if tariff < 0:
                errors[f"sequence[{i}].tariff"] = "Tariff must be non-negative"

        except (ValueError, TypeError):
            errors[f"sequence[{i}]"] = f"All fields must be numeric values"

    return len(errors) == 0, errors


def validate_user_credentials(data: Dict[str, Any]) -> Tuple[bool, Dict[str, str]]:
    """
    Validate user registration/login credentials

    Args:
        data: User credentials dictionary

    Returns:
        Tuple of (is_valid, errors_dict)
    """
    errors = {}

    # Check required fields
    if "username" not in data:
        errors["username"] = "Username is required"

    if "password" not in data:
        errors["password"] = "Password is required"

    if errors:
        return False, errors

    username = str(data.get("username", ""))
    password = str(data.get("password", ""))

    # Validate username or email
    if len(username) < 3:
        errors["username"] = "Username must be at least 3 characters long"

    if len(username) > 50:
        errors["username"] = "Username must not exceed 50 characters"

    username_pattern = r"^[a-zA-Z0-9_]+$"
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not (re.match(username_pattern, username) or re.match(email_pattern, username)):
        errors["username"] = (
            "Username must be alphanumeric/underscore or a valid email address"
        )

    # Validate password for registration
    if len(password) < 6:
        errors["password"] = "Password must be at least 6 characters long"

    if len(password) > 100:
        errors["password"] = "Password must not exceed 100 characters"

    return len(errors) == 0, errors


def sanitize_string(value: str, max_length: int = 100) -> str:
    """
    Sanitize string input

    Args:
        value: String to sanitize
        max_length: Maximum allowed length

    Returns:
        Sanitized string
    """
    if not isinstance(value, str):
        return ""

    # Remove leading/trailing whitespace
    value = value.strip()

    # Limit length
    value = value[:max_length]

    return value
