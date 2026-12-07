import logging

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)

class ApiClient:
    """所有接口请求的统一出口，便于集中加日志、鉴权、重试"""

    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        # 公开演示接口偶发超时/限流，加轻量重试避免网络抖动造成流水线假失败
        retry = Retry(
            connect=2,
            read=2,
            status=2,
            backoff_factor=1.0,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=None,
        )
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def request(self, method: str, path: str, expect_status: int = None, **kwargs):
        url = f"{self.base_url}{path}"
        kwargs.setdefault("timeout", self.timeout)

        logger.info("--> %s %s params=%s json=%s",
                    method, url, kwargs.get("params"), kwargs.get("json"))
        resp = self.session.request(method, url, **kwargs)
        logger.info("<-- %s %s", resp.status_code, resp.text[:500])

        # 关键点：默认不抛异常，让用例自己判断状态码是否符合预期
        if expect_status is not None and resp.status_code != expect_status:
            raise AssertionError(
                f"{method} {url} 期望状态码 {expect_status}，实际 {resp.status_code}，"
                f"响应：{resp.text[:300]}"
            )
        return resp

    def set_token(self, token: str):
        """登录后把 token 注入会话，后续所有请求自动带上"""
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, path: str, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs):
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs):
        return self.request("DELETE", path, **kwargs)

    def close(self):
        self.session.close()