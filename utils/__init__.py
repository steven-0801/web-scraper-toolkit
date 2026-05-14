"""
Utilities package for web scraper toolkit
Provides reusable functions for:
- Data saving (CSV, JSON, SQLite)
- Request headers and User-Agent management
- Delay, retry, and rate limiting
- Logging setup
- Data validation and cleaning
"""

from .save_data import save_to_csv, save_to_json, save_to_sqlite
from .common_headers import get_headers, get_random_user_agent
from .delay import random_delay, retry_on_failure, rate_limit
from .logger import setup_logger
from .validators import (
    clean_price, clean_rating, clean_text,
    is_valid_record, deduplicate_by_key
)

__all__ = [
    # Save data
    'save_to_csv', 'save_to_json', 'save_to_sqlite',
    # Headers
    'get_headers', 'get_random_user_agent',
    # Delay
    'random_delay', 'retry_on_failure', 'rate_limit',
    # Logger
    'setup_logger',
    # Validators
    'clean_price', 'clean_rating', 'clean_text',
    'is_valid_record', 'deduplicate_by_key'
]