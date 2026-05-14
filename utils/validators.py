"""
Data validation and cleaning: ensure scraped data is clean and usable
"""

import re
from typing import List, Dict, Any, Optional, Callable


def clean_price(price_str: Any) -> Optional[float]:
    """
    Extract numeric price from string
    
    Examples:
        '£51.77' -> 51.77
        '$29.99' -> 29.99
        '€19,99' -> 19.99
        'Free' -> None
    
    Args:
        price_str: Raw price string
    
    Returns:
        Float price or None
    """
    if not price_str:
        return None
    
    # Convert to string if not already
    price_str = str(price_str)
    
    # Extract numbers, decimal points, and commas
    # Remove currency symbols and spaces
    cleaned = re.sub(r'[^\d\.,]', '', price_str)
    
    # Handle European format (comma as decimal)
    if ',' in cleaned and '.' not in cleaned:
        cleaned = cleaned.replace(',', '.')
    # Handle cases with both (e.g., "1,234.56")
    elif ',' in cleaned and '.' in cleaned:
        cleaned = cleaned.replace(',', '')
    
    try:
        return float(cleaned)
    except ValueError:
        return None


def clean_rating(rating_str: Any) -> int:
    """
    Convert rating text to number
    
    Examples:
        'Five' -> 5
        'One' -> 1
        '5' -> 5
    
    Args:
        rating_str: Raw rating string
    
    Returns:
        Integer rating (0-5)
    """
    if not rating_str:
        return 0
    
    rating_str = str(rating_str).strip().lower()
    
    rating_map = {
        'five': 5, '5': 5, '5.0': 5,
        'four': 4, '4': 4, '4.0': 4,
        'three': 3, '3': 3, '3.0': 3,
        'two': 2, '2': 2, '2.0': 2,
        'one': 1, '1': 1, '1.0': 1,
        'zero': 0, '0': 0,
    }
    
    return rating_map.get(rating_str, 0)


def clean_text(text: Any, max_length: int = None) -> str:
    """
    Clean and normalize text
    
    Args:
        text: Raw text
        max_length: Optional maximum length
    
    Returns:
        Cleaned text string
    """
    if not text:
        return ''
    
    text = str(text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    # Remove special characters (optional)
    # text = re.sub(r'[^\w\s\.\,\!\?\-\'\"]', '', text)
    
    if max_length and len(text) > max_length:
        text = text[:max_length] + '...'
    
    return text


def is_valid_record(record: Dict[str, Any], required_fields: List[str]) -> bool:
    """
    Check if a record has all required fields
    
    Args:
        record: Dictionary record
        required_fields: List of required field names
    
    Returns:
        True if all required fields are present and non-empty
    """
    for field in required_fields:
        value = record.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            return False
    return True


def deduplicate_by_key(
    data: List[Dict[str, Any]], 
    key: str = 'title',
    keep_first: bool = True
) -> List[Dict[str, Any]]:
    """
    Remove duplicates based on a specific key
    
    Args:
        data: List of dictionaries
        key: Key to check for duplicates
        keep_first: Keep first occurrence (True) or last (False)
    
    Returns:
        Deduplicated list
    """
    seen = {}
    result = []
    
    if keep_first:
        # Keep first occurrence
        for item in data:
            item_key = item.get(key)
            if item_key is not None and item_key not in seen:
                seen[item_key] = True
                result.append(item)
    else:
        # Keep last occurrence (reverse, dedupe, then reverse back)
        for item in reversed(data):
            item_key = item.get(key)
            if item_key is not None and item_key not in seen:
                seen[item_key] = True
                result.append(item)
        result.reverse()
    
    return result


def filter_by_condition(
    data: List[Dict[str, Any]], 
    condition: Callable[[Dict[str, Any]], bool]
) -> List[Dict[str, Any]]:
    """
    Filter data based on a condition function
    
    Args:
        data: List of dictionaries
        condition: Function that returns True for items to keep
    
    Returns:
        Filtered list
    """
    return [item for item in data if condition(item)]


def validate_price_range(
    data: List[Dict[str, Any]], 
    price_field: str = 'price',
    min_price: float = 0,
    max_price: float = float('inf')
) -> List[Dict[str, Any]]:
    """
    Filter records by price range
    
    Args:
        data: List of dictionaries
        price_field: Name of price field
        min_price: Minimum price (inclusive)
        max_price: Maximum price (inclusive)
    
    Returns:
        Filtered list
    """
    result = []
    for item in data:
        price = item.get(price_field)
        if price is not None and min_price <= price <= max_price:
            result.append(item)
    return result