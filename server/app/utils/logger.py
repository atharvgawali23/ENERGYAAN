"""
Centralized logging configuration for EnerGyaan
"""

import logging
import logging.handlers
from pathlib import Path
from datetime import datetime

# Create logs directory if it doesn't exist
LOG_DIR = Path(__file__).parent.parent.parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configure logger
logger = logging.getLogger("EnerGyaan")
logger.setLevel(logging.DEBUG)

# Log file path
log_file = LOG_DIR / f"energyaam_{datetime.now().strftime('%Y%m%d')}.log"

# File handler - logs to file
file_handler = logging.handlers.RotatingFileHandler(
    log_file,
    maxBytes=10 * 1024 * 1024,  # 10MB per file
    backupCount=5,  # Keep 5 backup files
)
file_handler.setLevel(logging.DEBUG)

# Console handler - logs to console
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Formatter
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers to logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)


def get_logger(module_name: str = "EnerGyaan") -> logging.Logger:
    """
    Get a logger instance for a specific module

    Args:
        module_name: Name of the module requesting the logger

    Returns:
        logging.Logger: Configured logger instance
    """
    return logging.getLogger(module_name)


# Log startup
logger.info("=" * 50)
logger.info("EnerGyaan Application Started")
logger.info("=" * 50)
