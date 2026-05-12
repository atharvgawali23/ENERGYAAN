"""
Centralized model loading with dynamic paths
Handles loading of pre-trained ML models (XGBoost and LSTM)
"""

import joblib
import numpy as np
from pathlib import Path
from typing import Tuple, Any
from app.utils.logger import get_logger

logger = get_logger(__name__)

# Get the base path dynamically
BASE_DIR = Path(__file__).parent.parent.parent
MODELS_DIR = BASE_DIR / "models"

# Model paths
XGBOOST_MODEL_PATH = MODELS_DIR / "xgboost" / "xgb_energy_model.pkl"
LSTM_MODEL_PATH = MODELS_DIR / "lstm" / "lstm_energy_model.h5"
LSTM_SCALER_PATH = MODELS_DIR / "lstm" / "lstm_scaler.pkl"


class ModelLoader:
    """
    Handles loading and caching of ML models
    """

    # Class-level cache
    _xgb_model = None
    _lstm_model = None
    _lstm_scaler = None

    @classmethod
    def load_xgboost_model(cls) -> Any:
        """
        Load XGBoost model with caching

        Returns:
            Loaded XGBoost model

        Raises:
            FileNotFoundError: If model file not found
            Exception: If model loading fails
        """
        if cls._xgb_model is not None:
            logger.debug("Using cached XGBoost model")
            return cls._xgb_model

        try:
            logger.info(f"Loading XGBoost model from: {XGBOOST_MODEL_PATH}")
            if not XGBOOST_MODEL_PATH.exists():
                raise FileNotFoundError(
                    f"XGBoost model not found at {XGBOOST_MODEL_PATH}"
                )

            cls._xgb_model = joblib.load(XGBOOST_MODEL_PATH)
            logger.info("XGBoost model loaded successfully")
            return cls._xgb_model

        except Exception as e:
            logger.error(f"Error loading XGBoost model: {str(e)}")
            raise

    @classmethod
    def load_lstm_model(cls) -> Tuple[Any, Any]:
        """
        Load LSTM model and scaler with caching

        Returns:
            Tuple of (lstm_model, lstm_scaler)

        Raises:
            FileNotFoundError: If model files not found
            Exception: If model loading fails
        """
        if cls._lstm_model is not None and cls._lstm_scaler is not None:
            logger.debug("Using cached LSTM model and scaler")
            return cls._lstm_model, cls._lstm_scaler

        try:
            # Import TensorFlow here to avoid startup delays
            from tensorflow.keras.models import load_model as keras_load_model  # type: ignore

            # Load LSTM model
            logger.info(f"Loading LSTM model from: {LSTM_MODEL_PATH}")
            if not LSTM_MODEL_PATH.exists():
                raise FileNotFoundError(f"LSTM model not found at {LSTM_MODEL_PATH}")

            cls._lstm_model = keras_load_model(LSTM_MODEL_PATH, compile=False)
            logger.info("LSTM model loaded successfully")

            # Load LSTM scaler
            logger.info(f"Loading LSTM scaler from: {LSTM_SCALER_PATH}")
            if not LSTM_SCALER_PATH.exists():
                raise FileNotFoundError(f"LSTM scaler not found at {LSTM_SCALER_PATH}")

            cls._lstm_scaler = joblib.load(LSTM_SCALER_PATH)
            logger.info("LSTM scaler loaded successfully")

            return cls._lstm_model, cls._lstm_scaler

        except Exception as e:
            logger.error(f"Error loading LSTM model: {str(e)}")
            raise

    @classmethod
    def clear_cache(cls) -> None:
        """Clear loaded models from memory"""
        cls._xgb_model = None
        cls._lstm_model = None
        cls._lstm_scaler = None
        logger.info("Model cache cleared")
