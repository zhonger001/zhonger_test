import toml
from project_tools import PublicFunction 
from project_API import project_login, project_user_manage
import datetime
import os
import pytest

base_dir = os.path.dirname(os.path.abspath(__file__))
project_TestCase = os.path.join(base_dir, 'project_TestCase.xlsx')
project_api = os.path.join(base_dir, 'project_api.toml')
project_cfg = os.path.join(base_dir, 'project_cfg.toml')
pf = PublicFunction()
# 这是一个示例文件，展示了如何编写API测试用例和接口调用方法。实际项目中需要根据具体的接口文档和业务需求进行编写。

# 用户登录模块测试用例
class Test_Login:

    # 这是一种测试用例的设计方式，编写一个测试方法，遍历读取测试数据，进行断言，并将结果写回Excel表格中。
    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='登录', module='所属功能模块', moduleValue='登录', column='测试数据'))
    def test_login(self, test_data, expected, excel_row, case_id):
        project = project_login()
        login_url = toml.load(open(project_api, 'r', encoding='utf-8')).get('Login').get('login_url')

        respone_login = project.login(url=login_url, data=test_data)
        try:
            assert respone_login.status_code == expected.get('status_code') and respone_login.json().get('msg') == expected.get('msg')
            pf.workbook_save(path=project_TestCase, sheet='登录', row=excel_row+2, column=8, 
                                value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Pass")               
        except AssertionError as e: 
            pf.workbook_save(path=project_TestCase, sheet='登录', row=excel_row+2, column=8, 
                            value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Fail")
            raise AssertionError(f"登录接口测试失败，错误信息：{e}，响应参数：{respone_login.json() if respone_login else '无响应'}")    
   
    # 这是另一种测试用例的设计方式，每个测试用例一个方法，分别测试不同的场景。
    @pytest.mark.skip
    def test_login_fail(self):
        project = project_login()
        login_url = toml.load(open(project_api, 'r', encoding='utf-8')).get('Login').get('login_url')
        test_data = {
            "username": "admin",
            "password": "wrongpassword"
        }
        respone_login = project.login(url=login_url, data=test_data)
        assert respone_login == '登录失败'

    @pytest.mark.skip
    def test_login_exception(self):
        project = project_login()
        login_url = toml.load(open(project_api, 'r', encoding='utf-8')).get('Login').get('login_url')
        test_data = {
            "username": "admin",
            "password": None
        }
        respone_login = project.login(url=login_url, data=test_data)
        assert respone_login == '登录失败'


# 用户管理模块测试用例
class TestUserManage:

    def setup_class(self):
        self.login = project_login()
        # 也可以从conftest的api_session中获取登录后的session，进行接口测试，这样就不需要在每个测试类中都进行登录操作了。
        self.token = self.login.get_token(url=toml.load(open(project_api, 'r', encoding='utf-8')).get('Login').get('login_url'), 
                                          data={"username": "admin", "password": "123456"})
        self.headers = {"Content-Type": "application/json", "Authorization": self.token}
        

    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='用户管理', module='所属功能模块', moduleValue='搜索', column='测试数据'))
    def test_srearch_user(self, test_data, expected, excel_row, case_id):
        project = project_user_manage()

        srech_url = toml.load(open(project_api, 'r', encoding='utf-8'))['UserManage']['srech_user_url']
        try:
            respone = project.srearch_user(url=srech_url, json=test_data, headers=self.headers)
            assert respone.status_code == 200 and respone.json().get('msg') == expected.get('msg')
            pf.workbook_save(path=project_TestCase, sheet='用户管理', row=excel_row+2, column=8, 
                                value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Pass")
        except AssertionError as e:
            pf.workbook_save(path=project_TestCase, sheet='用户管理', row=excel_row+2, column=8, 
                                value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Fail")
            raise AssertionError(f"搜索用户接口测试失败，错误信息：{e}，响应参数：{respone.json() if respone else '无响应'}")

    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='用户管理', module='所属功能模块', moduleValue='新增用户', column='测试数据'))
    def test_add_user(self, test_data, expected, excel_row, case_id):
        project = project_user_manage()

        url = toml.load(open(project_api, 'r', encoding='utf-8'))['UserManage']['add_user_url']
        try:
            respone = project.add_user(url=url, json_data=test_data, headers=self.headers)
            assert respone.status_code == 200 and respone.json().get('msg') == expected.get('msg')
            pf.workbook_save(path=project_TestCase, sheet='用户管理', row=excel_row+2, column=8, 
                                value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Pass")
        except AssertionError as e:
            pf.workbook_save(path=project_TestCase, sheet='用户管理', row=excel_row+2, column=8, 
                                value=f"{datetime.datetime.now().strftime('%y%m%d')}-{case_id}-Fail")
            assert False, f"新增用户请求失败，响应参数：{respone.text}"

# 后续的业务模块测试用例可以按照上述两种设计方式进行编写，具体选择哪种方式可以根据实际项目需求和团队习惯来决定。
