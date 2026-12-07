<h1 align="center">API Test Demo 🚀</h1>

<p align="center">
  基于 <strong>Pytest + Requests + Allure</strong> 的 YAML 数据驱动接口自动化测试框架，集成 <strong>GitHub Actions</strong> 持续集成与 <strong>Docker</strong> 容器化执行
  <a href="https://zg-886.github.io/api-test-demo">
    <img src="https://img.shields.io/badge/📊_查看最新测试报告-Click_Here-FF6F00?style=flat-square" alt="Allure Report"/>
  </a>
</p>
<img width="1235" height="683" alt="image" src="https://github.com/user-attachments/assets/a00afd3f-51ef-4ecd-bd94-7e8705ee73fe" />

<p align="center">
  <a href="https://github.com/ZG-886/api-test-demo/actions/workflows/api_test.yaml">
    <img src="https://img.shields.io/github/actions/workflow/status/ZG-886/api-test-demo/api_test.yaml?branch=main&style=flat-square&logo=githubactions&label=CI" alt="CI Status"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Pytest-9.x-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Allure-Report-FF6F00?style=flat-square&logo=allure&logoColor=white" alt="Allure"/>
</p>

---

## 📌 项目简介

本项目是一套可落地的**接口自动化测试框架**，采用分层设计思想，将「请求封装」「测试数据」「测试用例」「报告输出」完全解耦。演示对象为公开假数据服务 [jsonplaceholder](https://jsonplaceholder.typicode.com)。

核心目标是解决手工接口测试中**回归效率低、数据管理混乱、结果不直观、无法接入流水线**的问题。代码推送到 GitHub 后，Actions 会自动构建 Docker 镜像、在容器内执行全部用例、生成 Allure 报告并发布为 GitHub Pages 在线报告，全程无需人工干预。

---

## 🛠 技术栈

| 技术 | 版本 | 作用 |
|---|---|---|
| Python | 3.12 | 脚本开发语言 |
| Pytest | 9.x | 测试框架，负责用例发现、执行、参数化、fixture 管理 |
| Requests | 2.x | HTTP 请求库，封装统一的请求入口（内置失败重试） |
| PyYAML | 6.x | 解析 YAML 测试数据，实现数据驱动 |
| jsonschema | 4.x | 响应结构校验，保证接口契约稳定 |
| allure-pytest | 2.16 | 用例执行时产出 Allure 原始结果 |
| Allure Commandline | 2.27 | 生成可视化测试报告（独立 Java 程序，CI 自动安装） |
| GitHub Actions | - | 持续集成：push/PR/手动/每日定时触发，自动发布在线报告 |
| Docker | - | 容器化执行环境，本地与 CI 行为一致 |

---

## 📂 项目结构

```text
api-test-demo/
├── .github/
│   └── workflows/
│       └── api_test.yaml         # GitHub Actions 流水线配置
├── data/
│   └── post_cases.yaml           # YAML 测试数据（数据驱动核心）
├── schema/
│   └── post_schema.py            # 响应结构定义：基于 jsonschema 的契约校验
├── api_client.py                 # 请求封装层：统一 base_url、公共 header、日志、重试
├── conftest.py                   # pytest 全局配置：fixture、多环境切换、公共前置后置
├── test_yaml_driven.py           # 数据驱动用例：读取 YAML 参数化执行
├── test_posts.py                 # 手写场景用例：契约校验、场景串联、登录态
├── postman/                      # Postman 导出的集合/环境（独立演示，不参与 pytest）
├── Dockerfile                    # 容器化执行环境
├── run.ps1                       # 本地一键执行脚本（跑用例 + 生成报告）
├── pytest.ini                    # pytest 运行配置
├── requirements.txt              # 依赖清单（含 allure-pytest，一条命令装齐）
└── README.md
```

**分层说明**：越靠上的文件越贴近业务、越容易变更；越靠下的模块越稳定、越应复用。

**两种用例组织方式并存**：
- `test_yaml_driven.py` —— 宽覆盖：同一接口的大量输入组合（边界值、特殊字符、各 HTTP 方法），加用例只改 YAML，不动代码；
- `test_posts.py` —— 深场景：跨接口串联（创建→查询）、条件断言、登录态等数据驱动表达不了的逻辑。

---

## ✨ 核心特性

- **数据驱动**：请求参数（method/path/json/params）与断言规则（状态码、契约、字段比对、资源 id、列表长度、列表字段一致性）全部来自 YAML，执行层通用解释。
- **请求统一封装**：`api_client.py` 收敛 base_url、超时、公共请求头、日志与自动重试，公开接口偶发超时不会造成流水线假失败。
- **契约校验**：`schema/post_schema.py` 用 jsonschema 定义响应结构，字段缺失或类型变更能被立即发现，而不只是校验状态码。
- **多环境切换**：命令行 `--base-url` 或环境变量 `API_BASE_URL` 即可切换目标环境，默认演示环境。
- **报告可读性强**：feature/story/severity 从 YAML 数据层动态注入，失败自动附上请求 URL、请求体、响应体，报告可直接交付给非技术人员。
- **CI 全自动**：`continue-on-error` + `if: always()` 组合，保证**即使用例失败，报告依然会生成并上传/发布**。

---

## 🚀 快速开始

### 1. 克隆仓库并创建虚拟环境

```bash
git clone https://github.com/ZG-886/api-test-demo.git
cd api-test-demo
python -m venv venv
```

### 2. 安装依赖（一条命令装齐，含 allure-pytest）

```bash
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

国内网络较慢时可加镜像源：`pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`

### 3. 执行测试

```bash
# 全部用例
pytest

# 仅数据驱动用例
pytest test_yaml_driven.py

# 产出 Allure 原始结果
pytest --alluredir=allure-results --clean-alluredir

# 切换目标环境
pytest --base-url=https://staging.example.com
$env:API_BASE_URL = "https://staging.example.com"; pytest   # PowerShell 环境变量方式
```

### 4. 生成并查看报告

需要额外安装 [Allure Commandline](https://github.com/allure-framework/allure2/releases)（Java 程序，无法通过 pip 安装）：

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

> 💡 也可以直接使用项目自带的一键脚本：`.\run.ps1`
> 不想装 Java 环境时，可用 `pytest --html=report.html` 生成纯 HTML 报告。

### 5. Docker 方式（与 CI 行为一致）

```bash
docker build -t api-test-demo .
docker run --rm api-test-demo
```

---

## 🔄 持续集成说明

流水线定义在 `.github/workflows/api_test.yaml`，触发方式：

| 触发方式 | 说明 |
|---|---|
| `push` to `main` | 代码推送到主干自动执行 |
| `pull_request` to `main` | 合并请求时自动执行，作为代码合入门禁 |
| `workflow_dispatch` | 支持在 Actions 页面手动触发 |
| `schedule`（cron） | 每日凌晨（UTC 02:00）自动执行回归测试 |

执行流程：

```text
Checkout 代码 → Docker Buildx 构建镜像（启用 Actions 缓存加速）
→ 容器内执行全部 pytest 用例 → 宿主机安装 Allure CLI 生成报告
→ 上传报告产物 → 发布到 GitHub Pages 提供在线访问
```

**查看报告**：
- 在线：仓库右侧 About 处的 GitHub Pages 链接（默认分支 gh-pages）
- 归档：进入仓库 **Actions** 页面 → 点击任意一次运行记录 → 页面底部 **Artifacts** 下载 `allure-report`

---

## 🐞 踩坑记录

**问题 1**：CI 中执行 `allure generate` 报错 `allure: command not found`，退出码 127。

**原因**：`pip install allure-pytest` 安装的只是 pytest 插件，用于产出 `allure-results/` 原始数据；而 `allure` 命令属于独立的 **Allure Commandline**（Java 程序），无法通过 pip 安装。GitHub Runner 每次都是全新的干净环境，因此找不到该命令。

**解决**：在流水线中增加一步，下载解压 Allure CLI 并将其 `bin` 目录追加到 `$GITHUB_PATH`：

```yaml
- name: Setup Allure Commandline
  run: |
    wget -q https://github.com/allure-framework/allure2/releases/download/2.27.0/allure-2.27.0.tgz
    tar -zxvf allure-2.27.0.tgz
    echo "$GITHUB_WORKSPACE/allure-2.27.0/bin" >> "$GITHUB_PATH"
```

**问题 2**：对 jsonplaceholder 执行「创建后查询」的用例总是 404。

**原因**：jsonplaceholder 是**只读假数据服务**，POST 会返回 201 并回显请求体，但数据并不落库，按新 id 再查必然 404。`test_posts.py` 中已按此真实行为编写断言并注释说明：接入真实项目时，把该处替换为真正的落库校验（期望 200 并比对字段）。

**问题 3**：公开演示接口偶发读超时，导致流水线随机变红。

**解决**：`api_client.py` 为会话挂载了 `urllib3.Retry`（连接/读取失败与 429/5xx 自动重试 2 次，退避 1 秒），瞬时抖动不再影响结果。

---

## 🗺 后续规划

- [x] 将 Allure 报告发布为 GitHub Pages，提供在线访问链接
- [x] 增加定时任务（cron），每日自动执行回归测试
- [x] 支持多环境配置切换（`--base-url` / `API_BASE_URL`）
- [x] CI 与本地脚本覆盖全部用例文件
- [ ] 接入钉钉 / 飞书机器人，测试完成后自动推送结果通知
- [ ] 引入 pytest-xdist 并行执行，缩短流水线耗时

---

## 📄 License

本项目仅供学习与技术交流使用。
