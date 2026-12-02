FROM python:3.12-slim

WORKDIR /app

# 先复制依赖文件，利用 Docker 层缓存（依赖没变就不重新安装）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir allure-pytest

# 再复制项目代码
COPY . .

# 安装 Allure 命令行工具（报告生成需要）
RUN apt-get update && apt-get install -y --no-install-recommends openjdk-17-jre-headless && \
    wget -q https://github.com/allure-framework/allure2/releases/内部工具/2.27.0/allure-2.27.0.tgz && \
    tar -zxvf allure-2.27.0.tgz -C /opt/ && \
    rm allure-2.27.0.tgz && \
    ln -s /opt/allure-2.27.0/bin/allure /usr/bin/allure && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# 默认执行测试
CMD ["pytest", "test_yaml_driven.py", "--alluredir=allure-results", "--clean-alluredir"]