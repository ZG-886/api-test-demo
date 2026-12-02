FROM python:3.12-slim

WORKDIR /app

# 只装 Python 依赖，不装 Java / Allure（报告生成在 CI 宿主机完成）
COPY requirements.txt .
RUN pip install --no-cache-dir --timeout 300 -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt && \
    pip install --no-cache-dir --timeout 300 -i https://pypi.tuna.tsinghua.edu.cn/simple allure-pytest

# 复制项目代码
COPY . .

# 默认执行测试，输出 allure 原始数据
CMD ["pytest", "test_yaml_driven.py", "--alluredir=allure-results", "--clean-alluredir"]