import logging

import pytest

from api_client import ApiClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def client():
    """整个测试会话共享一个客户端实例"""
    c = ApiClient(BASE_URL)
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