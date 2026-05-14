"""
Request headers management: User-Agent rotation, common headers
"""

import random
from fake_useragent import UserAgent

# 全局 UserAgent 实例
_ua = None

def get_ua_instance():
    """获取或创建 UserAgent 实例"""
    global _ua
    if _ua is None:
        _ua = UserAgent()
    return _ua


def get_random_user_agent() -> str:
    """
    Get a random User-Agent string
    
    Returns:
        Random User-Agent string
    """
    ua = get_ua_instance()
    return ua.random


def get_headers(custom_headers: dict = None) -> dict:
    """
    Get standard request headers with random User-Agent
    
    Args:
        custom_headers: Optional custom headers to merge
    
    Returns:
        Dictionary of headers
    """
    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    
    if custom_headers:
        headers.update(custom_headers)
    
    return headers


def get_json_headers(custom_headers: dict = None) -> dict:
    """
    Get headers for JSON API requests
    
    Args:
        custom_headers: Optional custom headers to merge
    
    Returns:
        Dictionary of headers for JSON requests
    """
    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'application/json, text/plain, */*',
        'Content-Type': 'application/json',
    }
    
    if custom_headers:
        headers.update(custom_headers)
    
    return headers


# 常见浏览器 User-Agent 列表（备用，当 fake-useragent 不可用时）
FALLBACK_USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120.0.0.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/17.1 Safari/605.1.15',
]

def get_fallback_user_agent() -> str:
    """获取备用 User-Agent（当 fake-useragent 失败时）"""
    return random.choice(FALLBACK_USER_AGENTS)