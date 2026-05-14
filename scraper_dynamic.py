"""
Dynamic Web Scraper - Quotes to Scrape (JavaScript 渲染)
Target: http://quotes.toscrape.com/js/
Skill: selenium
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from utils.save_data import save_to_csv, ensure_directory
from utils.delay import random_delay
from utils.logger import setup_logger

# 设置日志
logger = setup_logger('quotes_scraper', log_file='quotes_scraper.log')

# 输出目录
DATA_DIR = 'data'
LOGS_DIR = 'logs'

# 确保目录存在
ensure_directory(DATA_DIR)
ensure_directory(LOGS_DIR)


def setup_driver(headless=False):
    """配置 Chrome 驱动"""
    options = Options()
    if headless:
        options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--log-level=3')  # 减少控制台输出
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    driver = webdriver.Chrome(options=options)
    return driver


def scrape_quotes(driver, url):
    """爬取单页名言"""
    driver.get(url)
    
    # 等待页面加载完成
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'quote'))
    )
    
    quotes = []
    quote_elements = driver.find_elements(By.CLASS_NAME, 'quote')
    
    for quote in quote_elements:
        text = quote.find_element(By.CLASS_NAME, 'text').text
        author = quote.find_element(By.CLASS_NAME, 'author').text
        tags = [tag.text for tag in quote.find_elements(By.CLASS_NAME, 'tag')]
        
        quotes.append({
            'text': text,
            'author': author,
            'tags': ', '.join(tags)
        })
    
    return quotes


def scrape_all_quotes():
    """爬取所有页面"""
    driver = setup_driver(headless=False)
    all_quotes = []
    current_page = 1
    
    try:
        while True:
            url = f'http://quotes.toscrape.com/js/page/{current_page}/'
            logger.info(f"正在爬取第 {current_page} 页...")
            
            quotes = scrape_quotes(driver, url)
            
            if not quotes:
                break
            
            all_quotes.extend(quotes)
            current_page += 1
            random_delay(1, 2)
            
            # 尝试点击下一页
            try:
                next_button = driver.find_element(By.CLASS_NAME, 'next')
                if not next_button.is_enabled():
                    break
            except:
                break
                
    finally:
        driver.quit()
    
    return all_quotes


if __name__ == '__main__':
    print("="*50)
    print("Quotes Scraper (Selenium) 启动")
    print("="*50)
    
    logger.info("开始爬取 Quotes to Scrape (动态页面)")
    
    quotes_data = scrape_all_quotes()
    
    if quotes_data:
        save_to_csv(quotes_data, 'quotes.csv', folder=DATA_DIR)
        
        print(f"\n📊 统计信息：")
        print(f"  总名言数：{len(quotes_data)}")
        
        print("\n前 5 条数据预览：")
        for i, quote in enumerate(quotes_data[:5]):
            print(f"  {i+1}. {quote['author']}: {quote['text'][:50]}...")
    
    logger.info("爬取结束")