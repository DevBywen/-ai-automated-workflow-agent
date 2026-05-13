import requests
from base import log
from base.retry import retry


class BaseApi:
    def __init__(self, base_url, timeout=10, token=None, headers=None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

        # 设置默认请求头
        default_headers = {"Content-Type": "application/json"}
        if headers:
            default_headers.update(headers)
        self.session.headers.update(default_headers)

        # 设置token（支持Bearer或自定义格式）
        if token:
            self.set_token(token)

    def set_token(self, token, token_type="Bearer"):
        """
        设置认证token
        :param token: token值
        :param token_type: token类型，默认Bearer，也可以是空字符串或其他
        """
        if token_type:
            self.session.headers.update({"Authorization": f"{token_type} {token}"})
        else:
            self.session.headers.update({"Authorization": token})
        log.info(f"已设置认证token: {token_type} {token[:10]}...")

    @retry(max_attempts=3, delay=1, exceptions=(requests.RequestException,))
    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", self.timeout)
        log.info(f"API请求: {method} {url}")
        response = self.session.request(method, url, **kwargs)
        log.info(f"API响应: {response.status_code}")
        response.raise_for_status()
        return response

    def post(self, endpoint, json=None, data=None, **kwargs):
        return self.request("POST", endpoint, json=json, data=data, **kwargs)
