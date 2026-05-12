"""
Prediction Service - Handles business logic for energy predictions
"""

import numpy as np
import pandas as pd
from typing import Dict, Tuple, Any
from datetime import datetime

from app.models.model_loader import ModelLoader
from app.utils.validators import validate_energy_input, validate_lstm_sequence
from app.utils.logger import get_logger

logger = get_logger(__name__)


class PredictionService:
    """Service for handling energy predictions"""

    @staticmethod
    def handle_xgb_prediction(
        data: Dict[str, Any], user_id: int
    ) -> Tuple[bool, Dict[str, Any]]:
        """
        Handle XGBoost energy prediction

        Args:
            data: Dictionary with energy features
            user_id: User ID making the prediction

        Returns:
            Tuple of (success, response_dict)
        """
        try:
            logger.info(f"Processing XGBoost prediction for user {user_id}")

            # Validate input
            is_valid, errors = validate_energy_input(data)
            if not is_valid:
                logger.warning(f"Validation failed for XGBoost prediction: {errors}")
                return False, {"errors": errors}

            # Load model
            xgb_model = ModelLoader.load_xgboost_model()

            # Prepare features
            features = np.array(
                [
                    [
                        float(data["energy_usage_kWh"]),
                        float(data["temperature"]),
                        float(data["humidity"]),
                        float(data["tariff"]),
                    ]
                ]
            )

            # Make prediction
            prediction = xgb_model.predict(features)[0]
            prediction_value = round(float(prediction), 2)

            logger.info(
                f"XGBoost prediction successful: {prediction_value} kWh for user {user_id}"
            )

            return True, {
                "predicted_energy": prediction_value,
                "model": "xgboost",
                "input": data,
                "timestamp": datetime.utcnow().isoformat(),
            }

        except FileNotFoundError as e:
            logger.error(f"Model file not found: {str(e)}")
            return False, {"error": f"Model unavailable: {str(e)}"}

        except Exception as e:
            logger.error(f"Error in handle_xgb_prediction: {str(e)}", exc_info=True)
            return False, {"error": f"Prediction failed: {str(e)}"}

    @staticmethod
    def handle_lstm_prediction(
        data: Dict[str, Any], user_id: int
    ) -> Tuple[bool, Dict[str, Any]]:
        """
        Handle LSTM energy prediction

        Args:
            data: Dictionary with sequence data
            user_id: User ID making the prediction

        Returns:
            Tuple of (success, response_dict)
        """
        try:
            logger.info(f"Processing LSTM prediction for user {user_id}")

            # Validate input
            is_valid, errors = validate_lstm_sequence(data)
            if not is_valid:
                logger.warning(f"Validation failed for LSTM prediction: {errors}")
                return False, {"errors": errors}

            # Load model and scaler
            lstm_model, lstm_scaler = ModelLoader.load_lstm_model()

            # Prepare sequence
            sequence_df = pd.DataFrame(data["sequence"])
            expected_columns = ["energy", "temperature", "humidity", "tariff"]

            # Reorder columns to match expected order
            sequence_df = sequence_df[expected_columns]

            # Verify shape
            if sequence_df.shape != (24, 4):
                error_msg = (
                    f"Invalid sequence shape. Expected (24, 4), got {sequence_df.shape}"
                )
                logger.warning(error_msg)
                return False, {"error": error_msg}

            # Scale data
            scaled = lstm_scaler.transform(sequence_df)
            lstm_input = np.expand_dims(scaled, axis=0)

            # Make prediction
            prediction = lstm_model.predict(lstm_input)[0][0]

            # Inverse transform to get original scale
            predicted_energy = lstm_scaler.inverse_transform([[prediction, 0, 0, 0]])[
                0
            ][0]
            prediction_value = round(float(predicted_energy), 2)

            logger.info(
                f"LSTM prediction successful: {prediction_value} kWh for user {user_id}"
            )

            return True, {
                "predicted_energy": prediction_value,
                "model": "lstm",
                "input_summary": {
                    "sequence_length": 24,
                    "average_energy": round(float(sequence_df["energy"].mean()), 2),
                    "average_temperature": round(
                        float(sequence_df["temperature"].mean()), 2
                    ),
                },
                "timestamp": datetime.utcnow().isoformat(),
            }

        except FileNotFoundError as e:
            logger.error(f"Model file not found: {str(e)}")
            return False, {"error": f"Model unavailable: {str(e)}"}

        except Exception as e:
            logger.error(f"Error in handle_lstm_prediction: {str(e)}", exc_info=True)
            return False, {"error": f"Prediction failed: {str(e)}"}

    @staticmethod
    def log_prediction(
        user_id: int,
        model_type: str,
        input_data: Dict[str, Any],
        prediction: float,
        db: Any,
        Prediction: Any,
    ) -> bool:
        """
        Save prediction to database

        Args:
            user_id: User ID
            model_type: Type of model used ('xgb' or 'lstm')
            input_data: Input features
            prediction: Predicted value
            db: Database instance
            Prediction: Prediction model class

        Returns:
            bool: Success status
        """
        try:
            from sqlalchemy.dialects.sqlite import JSON

            new_prediction = Prediction(
                user_id=user_id,
                model=model_type,
                input_data=input_data,
                prediction=prediction,
            )
            db.session.add(new_prediction)
            db.session.commit()

            logger.info(f"Prediction logged for user {user_id}: {model_type} model")
            return True

        except Exception as e:
            logger.error(f"Error logging prediction: {str(e)}")
            db.session.rollback()
            return False
