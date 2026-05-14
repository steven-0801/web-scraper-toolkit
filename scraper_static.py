"""
Static Web Scraper - Books to Scrape
Target: http://books.toscrape.com/
Skill: requests + BeautifulSoup
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.append(str(Path(__file__).parent))

import requests
from bs4 import BeautifulSoup
import time
from fake_useragent import UserAgent

# 导入 utils 模块
from utils.save_data import save_to_csv, ensure_directory
from utils.common_headers import get_headers
from utils.delay import random_delay, retry_on_failure
from utils.logger import setup_logger
from utils.validators import clean_price, clean_rating

# 设置日志
logger = setup_logger('books_scraper', log_file='books_scraper.log')

# 输出目录
DATA_DIR = 'data'
LOGS_DIR = 'logs'

# 确保目录存在
ensure_directory(DATA_DIR)
ensure_directory(LOGS_DIR)


def get_books(page_num=1):
    """爬取单页图书信息"""
    ua = UserAgent()
    headers = {'User-Agent': ua.random}
    
    url = f'http://books.toscrape.com/catalogue/page-{page_num}.html'
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"请求失败: {e}")
        return []
    
    soup = BeautifulSoup(response.text, 'html.parser')
    books = []
    
    for article in soup.select('article.product_pod'):
        title = article.h3.a['title']
        price_raw = article.select_one('p.price_color').text
        rating_raw = article.p['class'][1]
        in_stock = article.select_one('p.instock').text.strip() if article.select_one('p.instock') else 'Out of stock'
        
        books.append({
            'title': title,
            'price': clean_price(price_raw),
            'rating': clean_rating(rating_raw),
            'in_stock': in_stock,
            'page': page_num
        })
    
    return books


def scrape_all_books(max_pages=50):
    """爬取多页图书"""
    all_books = []
    
    for page in range(1, max_pages + 1):
        logger.info(f"正在爬取第 {page} 页...")
        books = get_books(page)
        
        if not books:
            logger.warning(f"第 {page} 页无数据，停止爬取")
            break
        
        all_books.extend(books)
        random_delay(0.5, 1.5)  # 礼貌等待
    
    return all_books


if __name__ == '__main__':
    print("="*50)
    print("Books Scraper 启动")
    print("="*50)
    
    logger.info("开始爬取 Books to Scrape")
    
    # 爬取前 3 页（可修改）
    books_data = scrape_all_books(max_pages=3)
    
    if books_data:
        # 保存到 data/ 目录
        save_to_csv(books_data, 'books.csv', folder=DATA_DIR)
        
        print(f"\n📊 统计信息：")
        print(f"  总图书数：{len(books_data)}")
        
        # 显示前几条
        print("\n前 5 条数据预览：")
        for i, book in enumerate(books_data[:5]):
            print(f"  {i+1}. {book['title']} - £{book['price']} - {'⭐' * book['rating']}")
    
    logger.info("爬取结束")