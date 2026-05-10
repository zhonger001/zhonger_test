from selenium import webdriver
from project_CASE_UI import Login, ADDtab, product
import time
import os
from project_tools import PublicFunction
import pytest
import toml

base_dir = os.path.dirname(os.path.abspath(__file__))
project_TestCase = os.path.join(base_dir, 'project_TestCase.xlsx')
project_api = os.path.join(base_dir, 'project_api.toml')
project_cfg = os.path.join(base_dir, 'project_cfg.toml')
pf = PublicFunction()

class Test_Login:
    '''登录测试用例'''

    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='登录', module='所属功能模块', moduleValue='登录', column='测试数据'))
    def test_login(self, test_data, expected, excel_row, case_id):
        driver = webdriver.Chrome()
        project = toml.load(open(project_api, 'r', encoding='utf-8'))
        driver.get(project.get('Login').get('login_url'))
        driver.maximize_window()
        time.sleep(3)

        # 调用登录方法,获取测试数据中的用户名和密码进行登录测试
        username = test_data.get('username')
        password = test_data.get('password')
        login_page = Login(driver)
        login_page.test_login(username, password)
        time.sleep(3)

        try:
            assert "登录后才有的元素" in driver.title, '登录失败'
            pf.workbook_save(path=project_TestCase, sheet='登录', row=excel_row+2, column=8, 
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Pass")
        except AssertionError as e:
            pf.workbook_save(path=project_TestCase, sheet='登录', row=excel_row+2, column=8, 
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Fail")
            raise AssertionError(f"登录UI测试失败，错误信息：{e}")


class Test_Table_Manager:
    '''标签管理页面测试用例'''
    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='标签管理', module='所属功能模块', moduleValue='标签管理', column='测试数据'))
    def addtab(self, test_data, expected, excel_row, case_id):
        driver = webdriver.Chrome()
        project = toml.load(open(os.path.join(base_dir, 'project_api.toml'), 'r', encoding='utf-8'))
        driver.get(project.get('Login').get('login_url'))
        driver.maximize_window()
        time.sleep(3)


        login_page = Login(driver)
        login_page.test_login("admin", "123456")
        time.sleep(3)

        driver.get(project.get('TableManager').get('table_manager_url'))
        time.sleep(3)

        tabname = test_data.get('tabname')
        sort = test_data.get('sort')
        tab = ADDtab(driver)
        tab.add_tab(tabname=tabname, sort=sort)
        time.sleep(3)

        try:
            assert "添加后页面的元素" in driver.page_source, '添加标签失败'
            pf.workbook_save(path=project_TestCase, sheet='标签管理', row=excel_row+2, column=8,
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Pass")
        except AssertionError as e:
            pf.workbook_save(path=project_TestCase, sheet='标签管理', row=excel_row+2, column=8,
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Fail")
            raise AssertionError(f"添加标签UI测试失败，错误信息：{e}")

class Test_Product_Manager:
    '''商品管理测试用例'''

    @pytest.mark.parametrize("test_data, expected, excel_row, case_id", pf.get_test_data(path=project_TestCase, Sheet='商品管理', module='所属功能模块', moduleValue='商品管理', column='测试数据'))
    def addproduct(self, test_data, expected, excel_row, case_id):
        driver = webdriver.Chrome()
        project = toml.load(open(os.path.join(base_dir, 'project_api.toml'), 'r', encoding='utf-8'))
        driver.get(project.get('Login').get('login_url'))
        driver.maximize_window()
        time.sleep(3)

        login_page = Login(driver)
        login_page.test_login("admin", "123456")
        time.sleep(3)

        project = toml.load(open(os.path.join(base_dir, 'project_api.toml'), 'r', encoding='utf-8'))
        driver.get(project.get('ProductManager').get('product_manager_url'))
        time.sleep(3)

        productname = test_data.get('productname')
        productcode = test_data.get('productcode')
        brand = test_data.get('brand')
        price = test_data.get('price')
        product_page = product(driver)
        product_page.add_product(productname, productcode, brand, price)
        time.sleep(3)

        try:
            assert "添加后页面的元素" in driver.page_source, '添加商品失败'
            pf.workbook_save(path=project_TestCase, sheet='商品管理', row=excel_row+2, column=8,
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Pass")
        except AssertionError as e:
            pf.workbook_save(path=project_TestCase, sheet='商品管理', row=excel_row+2, column=8,
                                value=f"{time.strftime('%y%m%d')}-{case_id}-Fail")
            raise AssertionError(f"添加商品UI测试失败，错误信息：{e}")
