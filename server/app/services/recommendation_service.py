"""
Recommendation Service - Generates insights and recommendations based on predictions
"""

from typing import Dict, Any
from app.utils.logger import get_logger

logger = get_logger(__name__)


class RecommendationService:
    """Service for generating energy consumption recommendations"""

    @staticmethod
    def generate_recommendation(prediction_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate personalized recommendations based on energy prediction

        Args:
            prediction_data: Dictionary containing prediction results and input data

        Returns:
            Dictionary with recommendation message and actionable insights
        """
        try:
            predicted_energy = prediction_data.get("predicted_energy", 0)
            model_type = prediction_data.get("model", "unknown")

            # Get baseline depending on model type
            if model_type == "xgboost":
                input_data = prediction_data.get("input", {})
                baseline = float(input_data.get("energy_usage_kWh", 0))
            else:  # lstm
                input_summary = prediction_data.get("input_summary", {})
                baseline = float(input_summary.get("average_energy", 0))

            # Calculate percentage change
            if baseline > 0:
                change_percent = ((predicted_energy - baseline) / baseline) * 100
            else:
                change_percent = 0

            # Generate recommendations based on prediction level
            recommendations = RecommendationService._generate_recommendations(
                predicted_energy, baseline, change_percent, model_type
            )

            logger.info(f"Recommendations generated for {model_type} model prediction")

            return {
                "score": RecommendationService._calculate_efficiency_score(
                    predicted_energy
                ),
                "recommendations": recommendations,
                "estimated_savings": RecommendationService._calculate_savings(
                    predicted_energy
                ),
                "usage_trend": (
                    "increasing"
                    if change_percent > 10
                    else ("stable" if change_percent > -10 else "decreasing")
                ),
            }

        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            return {
                "score": 50,
                "recommendations": ["Unable to generate recommendations at this time"],
                "estimated_savings": 0,
                "usage_trend": "unknown",
            }

    @staticmethod
    def _generate_recommendations(
        predicted_energy: float, baseline: float, change_percent: float, model_type: str
    ) -> list:
        """
        Generate specific recommendations based on prediction analysis

        Args:
            predicted_energy: Predicted energy consumption
            baseline: Baseline/input energy value
            change_percent: Percentage change from baseline
            model_type: Type of model used for prediction

        Returns:
            List of recommendation messages
        """
        recommendations = []

        # High usage recommendations
        if predicted_energy > 15:
            recommendations.append(
                "⚠️ Your energy consumption is quite high. Consider reducing peak-hour usage."
            )
            recommendations.append(
                "💡 Tips: Use energy-efficient appliances, adjust thermostat, and reduce airtime for high-power devices."
            )

        # Moderate-high usage
        elif predicted_energy > 10:
            recommendations.append(
                "📊 Your energy consumption is moderate-to-high. Optimization is recommended."
            )
            recommendations.append(
                "🔌 Focus on reducing consumption during peak hours (typically 6-9 PM)."
            )

        # Normal usage
        elif predicted_energy > 5:
            recommendations.append("✅ Your energy consumption is within normal range.")
            recommendations.append(
                "🌱 Continue current practices and monitor usage trends."
            )

        # Low usage
        else:
            recommendations.append(
                "🎯 Excellent! Your energy consumption is well-optimized."
            )
            recommendations.append(
                "💚 You're doing great! Keep maintaining energy-efficient habits."
            )

        # Trend-based recommendations
        if change_percent > 20:
            recommendations.append(
                f"📈 Alert: Energy consumption is increasing by {abs(change_percent):.1f}%. Investigate potential causes."
            )
        elif change_percent < -20:
            recommendations.append(
                f"📉 Great progress! Energy consumption decreased by {abs(change_percent):.1f}%."
            )

        # Model-specific insights
        if model_type == "lstm":
            recommendations.append(
                "📋 Time-series analysis suggests monitoring hourly patterns for optimization opportunities."
            )
        elif model_type == "xgboost":
            recommendations.append(
                "🎯 Single-point prediction made. Consider tracking trends over time with multiple predictions."
            )

        return recommendations

    @staticmethod
    def _calculate_efficiency_score(predicted_energy: float) -> int:
        """
        Calculate energy efficiency score (0-100)

        Args:
            predicted_energy: Predicted energy value in kWh

        Returns:
            Efficiency score (0-100)
        """
        # Score ranges:
        # >20 kWh: 0-10 (very poor)
        # 15-20 kWh: 10-30 (poor)
        # 10-15 kWh: 30-50 (moderate)
        # 5-10 kWh: 50-75 (good)
        # <5 kWh: 75-100 (excellent)

        if predicted_energy <= 5:
            score = min(100, 75 + (5 - predicted_energy) * 5)
        elif predicted_energy <= 10:
            score = min(75, 50 + (10 - predicted_energy) * 5)
        elif predicted_energy <= 15:
            score = min(50, 30 + (15 - predicted_energy) * 4)
        elif predicted_energy <= 20:
            score = max(10, 30 - (predicted_energy - 15) * 4)
        else:
            score = max(0, 10 - (predicted_energy - 20) * 0.5)

        return int(score)

    @staticmethod
    def _calculate_savings(predicted_energy: float) -> float:
        """
        Calculate estimated cost savings if consumption is reduced by 10%

        Args:
            predicted_energy: Predicted energy value in kWh

        Returns:
            Estimated monthly savings in currency (assuming ₹8 per kWh)
        """
        rate_per_kwh = 8  # Indian electricity rate (approximate)
        daily_consumption = predicted_energy
        monthly_consumption = daily_consumption * 30
        reduction_target = monthly_consumption * 0.10  # 10% reduction
        potential_savings = reduction_target * rate_per_kwh

        return round(potential_savings, 2)
