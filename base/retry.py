import time
from functools import wraps
from base import log


def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        log.error(f"{func.__name__} 重试{max_attempts}次后失败: {e}")
                        raise
                    log.warning(f"{func.__name__} 第{attempts}次失败，{delay}s后重试: {e}")
                    time.sleep(delay)
        return wrapper
    return decorator
