import pytest
from jsonschema import validate

from schema.post_schema import POST_SCHEMA

@pytest.mark.parametrize("post_id, expect_status", [
    (1, 200),        # 正常存在的资源
    (50, 200),       # 另一个正常资源，验证不是硬编码
    (99999, 404),    # 不存在的资源，验证错误处理
])
def test_get_post(client, post_id, expect_status):
    resp = client.get(f"/posts/{post_id}", expect_status=expect_status)

    if expect_status == 200:
        body = resp.json()
        assert body["id"] == post_id, "返回的 id 与请求 id 不一致"
        assert body["title"], "title 不应为空"
        # 结构校验：字段类型漂移也能被发现
        validate(instance=body, schema=POST_SCHEMA)

def test_create_and_query_post(client):
    """场景串联：创建后立刻查询，验证数据真的落库了"""
    payload = {
        "title": "一天的接口测试练习",
        "body": "验证创建与查询的一致性",
        "userId": 7,
    }
    create_resp = client.post("/posts", json=payload, expect_status=201)
    new_id = create_resp.json()["id"]
    assert new_id, "创建接口未返回新资源 id"

    query_resp = client.get(f"/posts/{new_id}", expect_status=200)
    assert query_resp.json()["title"] == payload["title"], "查询到的标题与写入不一致"

def test_create_post_missing_field(client):
    """异常场景：缺少必填字段时，服务应给出明确的错误信号"""
    resp = client.post("/posts", json={"title": "只有标题"}, expect_status=201)
    # 注意：演示接口不会校验必填项，所以这里只演示断言写法。
    # 真实项目应断言为 400，并检查错误码和提示语。
    body = resp.json()
    assert "id" in body, "创建接口未返回资源标识"

def test_get_post_with_auth(auth_client):
    """需要登录态的用例：验证带 token 请求能正常返回"""
    resp = auth_client.get("/posts/1", expect_status=200)
    assert resp.json()["id"] == 1