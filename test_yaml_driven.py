from pathlib import Path

import allure
import pytest
import yaml
from jsonschema import validate

from schema.post_schema import POST_SCHEMA

DATA_FILE = Path(__file__).parent / "data" / "post_cases.yaml"

# YAML 里的 severity 是字符串，映射到 allure 的枚举
SEVERITY_MAP = {
    "blocker": allure.severity_level.BLOCKER,
    "critical": allure.severity_level.CRITICAL,
    "normal": allure.severity_level.NORMAL,
    "minor": allure.severity_level.MINOR,
    "trivial": allure.severity_level.TRIVIAL,
}


def load_cases():
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


CASES = load_cases()


def _attach(body, name):
    """把 bytes 转成可读文本再挂到报告附件"""
    if isinstance(body, bytes):
        body = body.decode("utf-8", "replace")
    allure.attach(str(body or ""), name, allure.attachment_type.TEXT)


@allure.feature("帖子管理")
class TestPostApi:

    @pytest.mark.parametrize("case", CASES, ids=lambda c: c["name"])
    def test_by_yaml(self, client, case):
        """数据驱动主用例：请求参数与断言规则全部来自 YAML，新增用例无需改代码"""
        req = case["request"]
        expect = case["expect"]

        # 用例元信息也取自数据层，报告可按 feature/story/severity 分层
        allure.dynamic.title(case["name"])
        allure.dynamic.story(req.get("story") or case.get("story", "默认场景"))
        allure.dynamic.severity(
            SEVERITY_MAP.get(case.get("severity", "normal"), allure.severity_level.NORMAL)
        )

        kwargs = {}
        if "json" in req:
            kwargs["json"] = req["json"]
        if "params" in req:
            kwargs["params"] = req["params"]

        with allure.step(f"发送 {req['method']} 请求：{req['path']}"):
            resp = client.request(req["method"], req["path"], **kwargs)
            _attach(resp.request.url, "请求URL")
            _attach(resp.request.body, "请求体")
            _attach(resp.text[:500], "响应体")

        with allure.step(f"校验状态码 == {expect['status_code']}"):
            assert resp.status_code == expect["status_code"], (
                f"期望状态码 {expect['status_code']}，实际 {resp.status_code}，"
                f"响应：{resp.text[:200]}"
            )

        # 错误响应没有业务字段，只校验状态码即可
        if resp.status_code >= 400:
            return

        body = resp.json()

        if expect.get("check_schema"):
            with allure.step("响应结构契约校验"):
                validate(instance=body, schema=POST_SCHEMA)

        if "fields" in expect:
            with allure.step("逐字段比对响应内容"):
                assert isinstance(body, dict), "按字段断言时响应应为 JSON 对象"
                for key, value in expect["fields"].items():
                    assert body.get(key) == value, (
                        f"字段 {key} 期望 {value!r}，实际 {body.get(key)!r}"
                    )

        if expect.get("has_id"):
            with allure.step("校验返回了新资源 id"):
                assert body.get("id"), f"响应未返回资源 id：{body}"

        if "list_length" in expect:
            with allure.step(f"校验列表长度 == {expect['list_length']}"):
                assert isinstance(body, list), "按列表长度断言时响应应为 JSON 数组"
                assert len(body) == expect["list_length"], (
                    f"期望 {expect['list_length']} 条，实际 {len(body)} 条"
                )

        if "all_fields_match" in expect:
            with allure.step("校验列表内每条记录字段一致"):
                assert isinstance(body, list), "响应应为 JSON 数组"
                for key, value in expect["all_fields_match"].items():
                    mismatched = [i for i, item in enumerate(body) if item.get(key) != value]
                    assert not mismatched, f"第 {mismatched} 条记录的 {key} 不等于 {value}"

    @allure.story("查询帖子")
    @allure.title("查询不存在的文章应返回404")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_not_found(self, client):
        resp = client.request("GET", "/posts/99999", expect_status=404)
        assert resp.status_code == 404
