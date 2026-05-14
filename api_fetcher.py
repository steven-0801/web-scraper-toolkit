"""
API Data Fetcher - GitHub API
Target: https://api.github.com/
Skill: requests + API 认证 + 分页处理
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

import requests
import pandas as pd
import time
from typing import List, Dict

from utils.save_data import save_to_csv, ensure_directory
from utils.delay import random_delay
from utils.logger import setup_logger

# 设置日志
logger = setup_logger('github_api', log_file='github_api.log')

# 输出目录
DATA_DIR = 'data'
LOGS_DIR = 'logs'

# 确保目录存在
ensure_directory(DATA_DIR)
ensure_directory(LOGS_DIR)


class GitHubAPI:
    def __init__(self, token=None):
        self.base_url = 'https://api.github.com'
        self.headers = {'Accept': 'application/vnd.github.v3+json'}
        if token:
            self.headers['Authorization'] = f'token {token}'
            logger.info("使用认证模式，请求限制更高")
        else:
            logger.info("使用无认证模式，请求限制为 60 次/小时")
    
    def get_user_repos(self, username: str) -> List[Dict]:
        """获取用户的仓库列表（支持分页）"""
        repos = []
        page = 1
        per_page = 100
        
        while True:
            url = f'{self.base_url}/users/{username}/repos'
            params = {'page': page, 'per_page': per_page, 'sort': 'updated'}
            
            try:
                response = requests.get(url, headers=self.headers, params=params)
                response.raise_for_status()
                
                data = response.json()
                if not data:
                    break
                
                repos.extend(data)
                logger.info(f"  获取第 {page} 页，{len(data)} 个仓库")
                
                # 检查是否有下一页
                if 'next' not in response.links:
                    break
                    
                page += 1
                random_delay(0.3, 0.7)
                
            except requests.RequestException as e:
                logger.error(f"请求失败: {e}")
                break
        
        return repos
    
    def parse_repo_data(self, repos: List[Dict]) -> pd.DataFrame:
        """解析仓库数据为 DataFrame"""
        parsed = []
        for repo in repos:
            parsed.append({
                'name': repo.get('name'),
                'full_name': repo.get('full_name'),
                'description': repo.get('description', '')[:100] if repo.get('description') else '',
                'stars': repo.get('stargazers_count', 0),
                'forks': repo.get('forks_count', 0),
                'watchers': repo.get('watchers_count', 0),
                'open_issues': repo.get('open_issues_count', 0),
                'language': repo.get('language'),
                'created_at': repo.get('created_at'),
                'updated_at': repo.get('updated_at'),
                'size_kb': repo.get('size', 0)
            })
        return pd.DataFrame(parsed)


def fetch_your_github_stats(username: str):
    """获取你自己的 GitHub 统计信息"""
    api = GitHubAPI()
    
    logger.info(f"正在获取用户 {username} 的仓库信息...")
    repos = api.get_user_repos(username)
    
    if repos:
        df = api.parse_repo_data(repos)
        df = df.sort_values('stars', ascending=False)
        
        # 保存到 data/ 目录
        save_to_csv(df.to_dict('records'), 'github_repos.csv', folder=DATA_DIR)
        
        # 统计信息
        print("\n📊 GitHub 统计摘要：")
        print(f"  总仓库数：{len(df)}")
        print(f"  总星标数：{df['stars'].sum()}")
        print(f"  总 Fork 数：{df['forks'].sum()}")
        print(f"  主要语言：{dict(df['language'].value_counts().head(3))}")
        
        return df
    else:
        logger.warning("未获取到仓库数据")
        return None


if __name__ == '__main__':
    print("="*50)
    print("GitHub API Fetcher 启动")
    print("="*50)
    
    YOUR_GITHUB_USERNAME = "steven-0801"
    
    df = fetch_your_github_stats(YOUR_GITHUB_USERNAME)
    
    if df is not None:
        print("\n🏆 Top 5 仓库（按星标数）：")
        print(df[['name', 'stars', 'forks', 'language']].head())
    
    logger.info("API 获取结束")