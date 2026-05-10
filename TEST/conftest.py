import requests
import pytest
from project_tools import PublicFunction 
from requests import Session
from typing import Iterator
import toml
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
project_TestCase = os.path.join(base_dir, 'project_TestCase.xlsx')
project_api = os.path.join(base_dir, 'project_api.toml')
project_cfg = os.path.join(base_dir, 'project_cfg.toml')

@pytest.fixture(scope='session')
def api_session() -> Iterator[Session]:
    # 填写不同的用户获取不同的session，进行接口测试
        login_data = {
            "user": 'admin',
            "password": '123456'
        }
        url = 'http://192.168.1.7/api/user'

        session = requests.Session()
        session.post(url=url, json=login_data, headers={"Content-Type": "application/json"}, timeout=10)
        yield session
        session.close()


def pytest_runtest_logreport(report):
    pf = PublicFunction()
    if report.when == "call" and report.outcome == "failed":
        # 获取异常信息（如果有）
        if hasattr(report, 'longrepr') and report.longrepr:
            error_msg = str(report.longrepr)
            pf.get_logger('Conftest').error("Test failed: %s\n%s", report.nodeid, error_msg)

def pytest_sessionfinish(session, exitstatus):
    pf = PublicFunction()
    if exitstatus == 0: # 所有测试用例都通过
        pf.get_logger('Conftest').info("All tests passed successfully!")
        with open(project_cfg,'r', encoding='utf-8') as f:
            config = toml.load(f)
        pf.send_email(receiver=config['Conftest']['receiver'],
                      subject=config['Conftest']['subject'],
                      body=config['Conftest']['success_body'])

    else:
        pf.get_logger('Conftest').warning("Some tests failed. Exit status: %s", exitstatus)
        with open(project_cfg, encoding='utf-8') as f:
            config = toml.load(f)
        pf.send_email(receiver=config['Conftest']['receiver'],
                      subject=config['Conftest']['subject'],
                      body=config['Conftest']['fail_body'])

# 示例：通过pytest的pytest_terminal_summary钩子收集结果
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    total = terminalreporter._numcollected  # 总用例数
    passed = len(terminalreporter.stats.get('passed', []))  # 成功数
    failed = len(terminalreporter.stats.get('failed', []))  # 失败数
    skipped = len(terminalreporter.stats.get('skipped', []))  # 跳过数
    return {"total": total, "passed": passed, "failed": failed, "skipped": skipped}


