from pathlib import Path

import allure
import pytest
import yaml

DATA_FILE = Path(__file__).parent / "data" / "post_cases.yaml"

def load_cases():
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)

CASES = load_cases()

@allure.feature("帖子管理")
class TestPostApi:

    @allure.story("查询帖子")
    @allure.title("{case[name]}")          # 👈 用 YAML 里的 name 当标题，中文不再乱码
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("case", CASES, ids=lambda c: c["name"])
    def test_by_yaml(self, client, case):
        with allure.step(f"发送 {case['method']} 请求: {case['path']}"):
            resp = client.request(
                case["method"],
                case["path"],
                expect_status=case["expect"]["status"],
            )

        with allure.step(f"校验响应状态码 == {case['expect']['status']}"):
            # 把请求和响应的原始数据附件化，失败时点开就能看到
            allure.attach(resp.url, name="请求URL", attachment_type=allure.attachment_type.TEXT)
            allure.attach(str(resp.status_code), name="实际状态码", attachment_type=allure.attachment_type.TEXT)
            assert resp.status_code == case["expect"]["status"]

    @allure.story("查询帖子")
    @allure.title("查询不存在的文章应返回404")
    @allure.severity(allure.severity_level.CRITICAL)   # 👈 异常分支标为 critical
    def test_not_found(self, client):
        resp = client.request("GET", "/posts/99999", expect_status=404)
        assert resp.status_code == 404