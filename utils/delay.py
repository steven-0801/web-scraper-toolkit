"""
Delay and retry utilities: random delay, retry decorator, rate limiting
"""

import time
import random
from functools import wraps
from typing import Callable, Any


def random_delay(min_seconds: float = 1.0, max_seconds: float = 3.0) -> float:
    """
    Random delay to mimic human behavior
    
    Args:
        min_seconds: Minimum delay in seconds
        max_seconds: Maximum delay in seconds
    
    Returns:
        Actual delay in seconds
    """
    delay = random.uniform(min_seconds, max_seconds)
    time.sleep(delay)
    return delay


def retry_on_failure(
    max_retries: int = 3, 
    delay: float = 2.0, 
    backoff: float = 2.0,
    exceptions: tuple = (Exception,)
):
    """
    Decorator: automatically retry on failure with exponential backoff
    
    Args:
        max_retries: Maximum number of retry attempts
        delay: Initial delay between retries in seconds
        backoff: Multiplier for delay increase each retry
        exceptions: Tuple of exceptions to catch and retry
    
    Example:
        @retry_on_failure(max_retries=5, delay=1)
        def fetch_url(url):
            return requests.get(url)
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"尝试 {attempt + 1}/{max_retries} 失败: {type(e).__name__}: {e}")
                    if attempt == max_retries - 1:
                        raise
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator


class RateLimiter:
    """
    Rate limiter for controlling request frequency
    
    Example:
        limiter = RateLimiter(requests_per_minute=30)
        for url in urls:
            limiter.wait()
            requests.get(url)
    """
    
    def __init__(self, requests_per_minute: float = 30):
        """
        Initialize rate limiter
        
        Args:
            requests_per_minute: Maximum requests allowed per minute
        """
        self.interval = 60.0 / requests_per_minute
        self.last_request_time = 0.0
    
    def wait(self) -> float:
        """
        Wait if necessary to respect rate limit
        
        Returns:
            Time waited in seconds
        """
        now = time.time()
        elapsed = now - self.last_request_time
        
        if elapsed < self.interval:
            wait_time = self.interval - elapsed
            time.sleep(wait_time)
            self.last_request_time = time.time()
            return wait_time
        else:
            self.last_request_time = now
            return 0.0
    
    def __call__(self) -> float:
        """Allow the limiter to be called as a function"""
        return self.wait()


def rate_limit(requests_per_minute: float = 30) -> RateLimiter:
    """
    Factory function to create a rate limiter
    
    Args:
        requests_per_minute: Maximum requests per minute
    
    Returns:
        RateLimiter instance
    
    Example:
        wait = rate_limit(30)
        for url in urls:
            wait()
            response = requests.get(url)
    """
    return RateLimiter(requests_per_minute)


def polite_sleep(seconds: float = 1.0):
    """
    Sleep with a console message for transparency
    
    Args:
        seconds: Number of seconds to sleep
    """
    print(f"⏳ 等待 {seconds} 秒...")
    time.sleep(seconds)