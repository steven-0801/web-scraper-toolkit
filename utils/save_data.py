"""
Data saving utilities: CSV, JSON, SQLite
"""

import json
import sqlite3
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any, Union


def ensure_directory(folder: str) -> Path:
    """确保目录存在，不存在则创建"""
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)
    return path


def save_to_csv(
    data: List[Dict[str, Any]], 
    filename: str, 
    folder: str = 'data'
) -> Path:
    """
    Save data to CSV file
    
    Args:
        data: List of dictionaries
        filename: Output filename (e.g., 'books.csv')
        folder: Output folder (default: 'data')
    
    Returns:
        Path to saved file
    """
    if not data:
        print("⚠️ 没有数据可保存")
        return None
    
    filepath = ensure_directory(folder) / filename
    
    df = pd.DataFrame(data)
    df.to_csv(filepath, index=False, encoding='utf-8-sig')
    print(f"✅ 已保存 {len(data)} 条记录到 {filepath}")
    return filepath


def save_to_json(
    data: List[Dict[str, Any]], 
    filename: str, 
    folder: str = 'data'
) -> Path:
    """
    Save data to JSON file
    
    Args:
        data: List of dictionaries
        filename: Output filename (e.g., 'books.json')
        folder: Output folder (default: 'data')
    
    Returns:
        Path to saved file
    """
    if not data:
        print("⚠️ 没有数据可保存")
        return None
    
    filepath = ensure_directory(folder) / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 已保存 {len(data)} 条记录到 {filepath}")
    return filepath


def save_to_sqlite(
    data: List[Dict[str, Any]], 
    table_name: str, 
    db_path: str = 'scraper_data.db',
    if_exists: str = 'replace'
) -> None:
    """
    Save data to SQLite database
    
    Args:
        data: List of dictionaries
        table_name: Name of the table
        db_path: Database file path
        if_exists: 'replace', 'append', or 'fail'
    """
    if not data:
        print("⚠️ 没有数据可保存")
        return
    
    df = pd.DataFrame(data)
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists=if_exists, index=False)
    conn.close()
    
    print(f"✅ 已保存 {len(data)} 条记录到数据库 {db_path} 的表 {table_name}")


def append_to_csv(
    data: List[Dict[str, Any]], 
    filename: str, 
    folder: str = 'data'
) -> Path:
    """
    Append data to existing CSV file
    
    Args:
        data: List of dictionaries
        filename: Output filename
        folder: Output folder
    
    Returns:
        Path to saved file
    """
    if not data:
        return None
    
    filepath = ensure_directory(folder) / filename
    df_new = pd.DataFrame(data)
    
    if filepath.exists():
        df_existing = pd.read_csv(filepath)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        df_combined.to_csv(filepath, index=False, encoding='utf-8-sig')
    else:
        df_new.to_csv(filepath, index=False, encoding='utf-8-sig')
    
    print(f"✅ 已追加 {len(data)} 条记录到 {filepath}")
    return filepath
