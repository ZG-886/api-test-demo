<h1 align="center">API Test Demo 🚀</h1>



<p align="center">

&#x20; 基于 <strong>Pytest + Requests + Allure</strong> 的 YAML 数据驱动接口自动化测试框架，集成 <strong>GitHub Actions</strong> 持续集成
<a href="https://zg-886.github.io/api-test-demo">
    <img src="https://img.shields.io/badge/📊_查看最新测试报告-Click_Here-FF6F00?style=flat-square" alt="Allure Report"/>
  </a>

</p>
<img width="1235" height="683" alt="image" src="https://github.com/user-attachments/assets/a00afd3f-51ef-4ecd-bd94-7e8705ee73fe" />

  
<p align="center">

&#x20; <a href="https://github.com/ZG-886/api-test-demo/actions/workflows/api\_test.yaml">

&#x20;   <img src="https://img.shields.io/github/actions/workflow/status/ZG-886/api-test-demo/api\_test.yaml?branch=main\&style=flat-square\&logo=githubactions\&label=CI" alt="CI Status"/>

&#x20; </a>

&#x20; <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square\&logo=python\&logoColor=white" alt="Python"/>

&#x20; <img src="https://img.shields.io/badge/Pytest-8.x-0A9EDC?style=flat-square\&logo=pytest\&logoColor=white" alt="Pytest"/>

&#x20; <img src="https://img.shields.io/badge/Allure-Report-FF6F00?style=flat-square\&logo=allure\&logoColor=white" alt="Allure"/>

&#x20; <a href="https://github.com/ZG-886/api-test-demo/stargazers">

&#x20;   <img src="https://img.shields.io/github/stars/ZG-886/api-test-demo?style=flat-square\&logo=github" alt="Stars"/>

&#x20; </a>

&#x20; <img src="https://img.shields.io/github/languages/code-size/ZG-886/api-test-demo?style=flat-square" alt="Code Size"/>

</p>



\---



\## 📌 项目简介



本项目是一套可落地的\*\*接口自动化测试框架\*\*，采用分层设计思想，将「请求封装」「测试数据」「测试用例」「报告输出」完全解耦。



核心目标是解决手工接口测试中\*\*回归效率低、数据管理混乱、结果不直观、无法接入流水线\*\*的问题。代码推送到 GitHub 后，Actions 会自动在云端 Ubuntu 环境安装依赖、执行用例、生成 Allure 报告并归档产物，全程无需人工干预。



\---



\## 🛠 技术栈



| 技术 | 版本 | 作用 |

|---|---|---|

| Python | 3.12 | 脚本开发语言 |

| Pytest | 8.x | 测试框架，负责用例发现、执行、参数化、fixture 管理 |

| Requests | 2.x | HTTP 请求库，封装统一的请求入口 |

| PyYAML | 6.x | 解析 YAML 测试数据，实现数据驱动 |

| jsonschema | 4.x | 响应结构校验，保证接口契约稳定 |

| Allure | 2.27 | 生成可视化测试报告，支持中文标题与模块分层 |

| GitHub Actions | - | 持续集成，自动触发测试与报告归档 |



\---



\## 📂 项目结构



```text

api-test-demo/

├── .github/

│   └── workflows/

│       └── api\_test.yaml      # GitHub Actions 流水线配置

├── data/

│   └── post\_cases.yaml        # YAML 测试数据（数据驱动核心）

├── api\_client.py              # 请求封装层：统一 base\_url、公共 header、请求方法

├── datapost\_schema.py         # 响应结构定义：基于 jsonschema 的契约校验

├── conftest.py                # pytest 全局配置：fixture、钩子、公共前置后置

├── test\_yaml\_driven.py        # 测试用例：读取 YAML 数据参数化执行

├── run.ps1                    # 本地一键执行脚本（跑用例 + 生成报告）

├── requirements.txt           # 依赖清单

└── README.md



```



\*\*分层说明\*\*：越靠上的文件越贴近业务、越容易变更；越靠下的模块越稳定、越应复用。



\---



\## ✨ 核心特性



\- \*\*数据驱动\*\*：测试用例与测试数据完全分离，新增用例只需在 `post\_cases.yaml` 中追加一段配置，无需改动 Python 代码。

\- \*\*请求统一封装\*\*：`api\_client.py` 收敛 base\_url、超时、公共请求头，避免在每个用例里重复造轮子。

\- \*\*契约校验\*\*：`datapost\_schema.py` 用 jsonschema 定义响应结构，字段缺失或类型变更能被立即发现，而不只是校验状态码。

\- \*\*报告可读性强\*\*：通过 `@allure.feature` / `@allure.story` / `@allure.title` 实现中文标题与模块分层，报告可直接交付给非技术人员。

\- \*\*CI 全自动\*\*：`continue-on-error` + `if: always()` 组合，保证\*\*即使用例失败，报告依然会生成并上传\*\*，方便定位问题。



\---



\## 🚀 快速开始



\### 1. 克隆仓库



```bash

git clone https://github.com/ZG-886/api-test-demo.git

cd api-test-demo



```



\### 2. 安装依赖



```bash

pip install -r requirements.txt

pip install allure-pytest



```



\### 3. 执行测试



```bash

pytest test\_yaml\_driven.py --alluredir=allure-results --clean-alluredir



```



\### 4. 生成并查看报告



需要额外安装 \[Allure Commandline](https://github.com/allure-framework/allure2/releases)（Java 程序，无法通过 pip 安装）：



```bash

allure generate allure-results -o allure-report --clean

allure open allure-report



```



> 💡 也可以直接使用项目自带的一键脚本：`.\\run.ps1`



\---



\## 🔄 持续集成说明



流水线定义在 `.github/workflows/api\_test.yaml`，触发方式：



| 触发方式 | 说明 |

|---|---|

| `push` to `main` | 代码推送到主干自动执行 |

| `pull\_request` to `main` | 合并请求时自动执行，作为代码合入门禁 |

| `workflow\_dispatch` | 支持在 Actions 页面手动触发 |



执行流程：



```text

Checkout 代码 → 安装 Python 3.12 → 安装依赖 → 安装 Allure CLI

→ 执行 pytest → 生成 Allure 报告 → 上传报告产物



```



\*\*查看报告\*\*：进入仓库 \*\*Actions\*\* 页面 → 点击任意一次运行记录 → 页面底部 \*\*Artifacts\*\* 下载 `allure-report` → 解压后用浏览器打开 `index.html`。



\---



\## 🐞 踩坑记录



\*\*问题\*\*：CI 中执行 `allure generate` 报错 `allure: command not found`，退出码 127。



\*\*原因\*\*：`pip install allure-pytest` 安装的只是 pytest 插件，用于产出 `allure-results/` 原始数据；而 `allure` 命令属于独立的 \*\*Allure Commandline\*\*（Java 程序），无法通过 pip 安装。GitHub Runner 每次都是全新的干净环境，因此找不到该命令。



\*\*解决\*\*：在流水线中增加一步，下载解压 Allure CLI 并将其 `bin` 目录追加到 `$GITHUB\_PATH`：



```yaml

\- name: Setup Allure Commandline

&#x20; run: |

&#x20;   wget -q https://github.com/allure-framework/allure2/releases/download/2.27.0/allure-2.27.0.tgz

&#x20;   tar -zxvf allure-2.27.0.tgz

&#x20;   echo " $ GITHUB\_WORKSPACE/allure-2.27.0/bin" >>  $ GITHUB\_PATH



```



\---



\## 🗺 后续规划




\- \[ ] 接入钉钉 / 飞书机器人，测试完成后自动推送结果通知

\- \[ ] 增加定时任务（cron），每日凌晨自动执行回归测试

\- \[ ] 支持多环境配置切换（测试环境 / 预发环境）

\- \[ ] 引入 pytest-xdist 并行执行，缩短流水线耗时



\---



\## 📄 License



本项目仅供学习与技术交流使用。

