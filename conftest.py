import logging
import os

import pytest

from api_client import ApiClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

DEFAULT_BASE_URL = "https://jsonplaceholder.typicode.com"


def pytest_addoption(parser):
    """注册命令行参数，支持多环境切换：
    pytest --base-url=https://staging.example.com
    或设置环境变量 API_BASE_URL
    """
    parser.addoption(
        "--base-url",
        action="store",
        default=None,
        help="接口测试的目标环境地址，优先级高于 API_BASE_URL 环境变量",
    )


@pytest.fixture(scope="session")
def base_url(request):
    """环境地址解析：命令行参数 > 环境变量 > 默认值"""
    return (
        request.config.getoption("--base-url")
        or os.environ.get("API_BASE_URL")
        or DEFAULT_BASE_URL
    )


@pytest.fixture(scope="session")
def client(base_url):
    """整个测试会话共享一个客户端实例"""
    logging.info("本次测试目标环境: %s", base_url)
    c = ApiClient(base_url)
    yield c
    c.close()

@pytest.fixture(scope="session")
def auth_client(client):
    """
    需要登录态的用例使用这个夹具。
    真实项目中把 /login 换成你自己的登录接口，
    从响应里取出 token 注入客户端。
    """
    # 演示用：jsonplaceholder 无鉴权，这里仅展示写法
    # resp = client.post("/login", json={"username": "demo", "password": "demo"},
    #                    expect_status=200)
    # client.set_token(resp.json()["token"])
    yield client

@pytest.fixture
def created_post(client):
    """造数据夹具：用例开始前创建资源，结束后清理"""
    resp = client.post(
        "/posts",
        json={"title": "接口测试演示数据", "body": "临时数据", "userId": 1},
        expect_status=201,
    )
    post_id = resp.json()["id"]
    yield post_id
    # 清理步骤，真实项目里对应用户删除接口
    client.delete(f"/posts/{post_id}")