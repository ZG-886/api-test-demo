# run.ps1 - 一键执行接口自动化测试
$ErrorActionPreference = "Stop"

Write-Host "=== 1. 激活虚拟环境 ===" -ForegroundColor Cyan
& "$PSScriptRoot\venv\Scripts\Activate.ps1"

Write-Host "=== 2. 安装依赖 ===" -ForegroundColor Cyan
pip install -r requirements.txt -q

Write-Host "=== 3. 执行测试 ===" -ForegroundColor Cyan
pytest test_yaml_driven.py --alluredir=allure-results --clean-alluredir
$exitCode = $LASTEXITCODE

Write-Host "=== 4. 生成 Allure 报告 ===" -ForegroundColor Cyan
allure generate allure-results -o allure-report --clean
allure open allure-report

exit $exitCode