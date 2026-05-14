"""
Logging setup: unified log format for debugging
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional


def setup_logger(
    name: str,
    log_file: Optional[str] = None,
    level: int = logging.INFO,
    console: bool = True
) -> logging.Logger:
    """
    Configure and return a logger instance
    
    Args:
        name: Logger name (usually __name__)
        log_file: Log file name (optional)
        level: Logging level (default: INFO)
        console: Whether to output to console
    
    Returns:
        Configured logger instance
    
    Example:
        logger = setup_logger(__name__, 'scraper.log')
        logger.info("Starting scraper...")
    """
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid duplicate handlers
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # File handler (if log_file specified)
    if log_file:
        # Create logs directory if it doesn't exist
        log_dir = Path('logs')
        log_dir.mkdir(exist_ok=True)
        
        # Add date to log filename if not already there
        if not any(ext in log_file for ext in ['.log', '.txt']):
            log_file = f"{log_file}.log"
        
        file_path = log_dir / log_file
        file_handler = logging.FileHandler(file_path, encoding='utf-8')
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    # Console handler
    if console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get an existing logger or create a basic one
    
    Args:
        name: Logger name
    
    Returns:
        Logger instance
    """
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        # Create a basic console handler if none exists
        console_handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        logger.setLevel(logging.INFO)
    
    return logger


class ScraperLogger:
    """
    Convenience wrapper for scraping-specific logging
    
    Example:
        log = ScraperLogger('books_scraper')
        log.start('Books to Scrape')
        log.page(1, 50)
        log.success(50)
        log.finish()
    """
    
    def __init__(self, name: str, log_file: Optional[str] = None):
        self.logger = setup_logger(name, log_file)
        self.start_time = None
    
    def start(self, target: str):
        """Log scraper start"""
        self.start_time = datetime.now()
        self.logger.info(f"🚀 开始爬取: {target}")
    
    def page(self, page_num: int, items_found: int = 0):
        """Log page progress"""
        self.logger.info(f"📄 正在爬取第 {page_num} 页... (找到 {items_found} 条)")
    
    def item(self, item_name: str, index: int = None):
        """Log individual item"""
        if index:
            self.logger.debug(f"  解析第 {index} 项: {item_name}")
        else:
            self.logger.debug(f"  解析: {item_name}")
    
    def success(self, total_items: int):
        """Log successful completion"""
        self.logger.info(f"✅ 爬取完成！共获取 {total_items} 条数据")
    
    def warning(self, message: str):
        """Log warning"""
        self.logger.warning(f"⚠️ {message}")
    
    def error(self, message: str):
        """Log error"""
        self.logger.error(f"❌ {message}")
    
    def finish(self):
        """Log finish with elapsed time"""
        if self.start_time:
            elapsed = datetime.now() - self.start_time
            self.logger.info(f"🏁 结束，总耗时: {elapsed.total_seconds():.1f} 秒")
        else:
            self.logger.info("🏁 爬取结束")