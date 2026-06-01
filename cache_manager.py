"""
Database cache and performance optimization layer
Implements intelligent caching strategies for improved performance
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Optional, Callable, TypeVar

import streamlit as st
import pandas as pd

from logger_util import logger, log_error

T = TypeVar('T')

# Cache directory
CACHE_DIR = Path(__file__).resolve().parent / ".cache"
CACHE_DIR.mkdir(exist_ok=True)


class CacheManager:
    """Intelligent cache manager for dashboard data."""
    
    DEFAULT_TTL = 300  # 5 minutes
    
    @staticmethod
    def _get_cache_key(prefix: str, **kwargs) -> str:
        """Generate a cache key from prefix and parameters."""
        key_str = f"{prefix}:{json.dumps(kwargs, sort_keys=True)}"
        return hashlib.md5(key_str.encode()).hexdigest()
    
    @staticmethod
    def _cache_file_path(cache_key: str) -> Path:
        """Get the file path for a cache key."""
        return CACHE_DIR / f"{cache_key}.cache"
    
    @staticmethod
    def get(cache_key: str, ttl: int = DEFAULT_TTL) -> Optional[Any]:
        """Retrieve value from cache if valid."""
        cache_file = CacheManager._cache_file_path(cache_key)
        
        if not cache_file.exists():
            return None
        
        try:
            with open(cache_file, 'r') as f:
                data = json.load(f)
            
            # Check TTL
            timestamp = data.get('timestamp', 0)
            if datetime.now().timestamp() - timestamp > ttl:
                cache_file.unlink()
                return None
            
            return data.get('value')
        except Exception as e:
            log_error(e, "Error reading from cache")
            return None
    
    @staticmethod
    def set(cache_key: str, value: Any) -> bool:
        """Store value in cache."""
        cache_file = CacheManager._cache_file_path(cache_key)
        
        try:
            with open(cache_file, 'w') as f:
                json.dump({
                    'value': value,
                    'timestamp': datetime.now().timestamp()
                }, f)
            return True
        except Exception as e:
            log_error(e, "Error writing to cache")
            return False
    
    @staticmethod
    def clear():
        """Clear all cache files."""
        try:
            for cache_file in CACHE_DIR.glob("*.cache"):
                cache_file.unlink()
            logger.info("Cache cleared successfully")
        except Exception as e:
            log_error(e, "Error clearing cache")
    
    @staticmethod
    def clear_pattern(pattern: str):
        """Clear cache files matching a pattern."""
        try:
            for cache_file in CACHE_DIR.glob(f"*{pattern}*.cache"):
                cache_file.unlink()
            logger.info(f"Cache cleared for pattern: {pattern}")
        except Exception as e:
            log_error(e, f"Error clearing cache pattern: {pattern}")


def cached_data_operation(
    ttl: int = CacheManager.DEFAULT_TTL,
    cache_prefix: str = "data"
):
    """Decorator for caching data operations."""
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        def wrapper(*args, **kwargs) -> T:
            # Generate cache key
            cache_key = CacheManager._get_cache_key(f"{cache_prefix}:{func.__name__}", *args, **kwargs)
            
            # Try to get from cache
            cached_value = CacheManager.get(cache_key, ttl=ttl)
            if cached_value is not None:
                logger.debug(f"Cache hit for {func.__name__}")
                return cached_value
            
            # Execute function
            logger.debug(f"Cache miss for {func.__name__}, executing...")
            result = func(*args, **kwargs)
            
            # Store in cache
            CacheManager.set(cache_key, result)
            
            return result
        return wrapper
    return decorator


class QueryOptimizer:
    """Optimizes data queries for performance."""
    
    @staticmethod
    def optimize_dataframe_filters(
        df: pd.DataFrame,
        filters: dict[str, Any]
    ) -> pd.DataFrame:
        """
        Apply filters to dataframe in optimal order.
        Filters are applied in order of selectivity (most selective first).
        """
        if df.empty:
            return df
        
        # Sort filters by estimated selectivity (descending)
        # This reduces memory usage by filtering out rows early
        filter_items = sorted(filters.items(), key=lambda x: (
            x[1] is not None,  # None values are applied last
            len(str(x[1])) if x[1] is not None else 0  # Shorter values first
        ))
        
        result = df.copy()
        for column, value in filter_items:
            if value is None:
                continue
            if column in result.columns:
                if isinstance(value, (list, tuple)):
                    result = result[result[column].isin(value)]
                else:
                    result = result[result[column] == value]
        
        return result
    
    @staticmethod
    def optimize_groupby(
        df: pd.DataFrame,
        group_columns: list[str],
        agg_funcs: dict[str, str]
    ) -> pd.DataFrame:
        """Optimize groupby operation."""
        if df.empty:
            return pd.DataFrame()
        
        # Only select needed columns
        needed_cols = set(group_columns) | set(agg_funcs.keys())
        available_cols = set(col for col in needed_cols if col in df.columns)
        
        if not available_cols:
            return pd.DataFrame()
        
        return df[list(available_cols)].groupby(group_columns).agg(agg_funcs).reset_index()


class MetricsCache:
    """Specialized cache for dashboard metrics."""
    
    @staticmethod
    def compute_metrics(
        df: pd.DataFrame,
        status_column: str = "status",
        date_column: str = "closed_date",
        start_column: str = "created_date"
    ) -> dict[str, Any]:
        """Compute and cache dashboard metrics."""
        if df.empty:
            return {
                "total": 0,
                "closed": 0,
                "open": 0,
                "avg_closure_days": 0.0,
                "closure_rate": 0.0,
            }
        
        total = len(df)
        closed_df = df[df[status_column] == "Closed"]
        open_df = df[df[status_column] != "Closed"]
        
        # Calculate average closure days safely
        if not closed_df.empty and date_column in closed_df.columns and start_column in closed_df.columns:
            try:
                closed_df_copy = closed_df.copy()
                closed_df_copy[date_column] = pd.to_datetime(closed_df_copy[date_column], errors='coerce')
                closed_df_copy[start_column] = pd.to_datetime(closed_df_copy[start_column], errors='coerce')
                closure_days = (closed_df_copy[date_column] - closed_df_copy[start_column]).dt.days
                avg_closure_days = float(closure_days.mean()) if not closure_days.isna().all() else 0.0
            except Exception as e:
                log_error(e, "Error calculating average closure days")
                avg_closure_days = 0.0
        else:
            avg_closure_days = 0.0
        
        closure_rate = round((len(closed_df) / total) * 100, 2) if total else 0.0
        
        return {
            "total": total,
            "closed": len(closed_df),
            "open": len(open_df),
            "avg_closure_days": round(avg_closure_days, 2),
            "closure_rate": closure_rate,
        }
