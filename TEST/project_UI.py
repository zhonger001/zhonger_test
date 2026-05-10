# coding=utf-8
import selenium.webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 
import os
from project_tools import PublicFunction

base_dir = os.path.dirname(os.path.abspath(__file__))

class BasePage:
    """基础页面类，包含公共方法"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.logger = PublicFunction().get_logger('BasePage')

    def find_element(self, by, value):
        """封装元素定位方法，增加等待机制"""
        try:
            element = self.wait.until(EC.presence_of_element_located((by, value)))
            return element
        except Exception as e:
            self.logger.error(f"元素定位失败，错误信息：{e}")
            return None
        
    def click_element(self, by, value):
        """封装点击方法"""
        element = self.find_element(by, value)
        if element:
            try:
                element.click()
            except Exception as e:
                self.logger.error(f"元素点击失败，错误信息：{e}")
        else:
            self.logger.error("无法点击元素，因为元素未找到。")

    def input_text(self, by, value, text):
        """封装输入文本方法"""
        element = self.find_element(by, value)
        if element:
            try:
                element.clear()
                element.send_keys(text)
            except Exception as e:
                self.logger.error(f"输入文本失败，错误信息：{e}")
        else:
            self.logger.error("无法输入文本，因为元素未找到。")

    def passed_verification(self, by, value):
        # 过滑块验证
        silider = self.find_element(by, value)
        action = ActionChains(self.driver)
        action.click_and_hold(silider).perform()
        action.move_by_offset(500,0).perform()
        time.sleep(0.5)
        action.release().perform()
        time.sleep(3)

    def close(self):
        self.driver.close()
        self.driver.quit()
        self.logger.info('退出浏览器')

class Login(BasePage):
    """登录"""
    username_inout = (By.XPATH, "//input[contains(@placeholder, '请输入账号')]")
    password_input = (By.XPATH, "//input[contains(@placeholder, '请输入密码')]")
    login_button = (By.XPATH, "//span[contains(normalize-space(), '登录')]")
    passed_verification_el = (By.XPATH, '//*[@id="app"]/div/div[2]/div[2]/div/form/div[3]/div/div/div[3]')

    # 或者把元素的定位方式和定位值放在toml配置文件或者测试用例文件中，读取配置文件获取元素信息，这样就不需要修改代码就可以适配UI界面的小改动。
    # pd = PublicFunction()
    # element = pd.get_test_data(path=os.path.join(base_dir, 'project_TestCase.xlsx'), Sheet='登录', module='所属功能模块', moduleValue='登录', column='元素定位')
    # username_inout = element.get('username_input')
    # password_input = element.get('password_input')
    # login_button = element.get('login_button')
    # passed_verification_el = element.get('passed_verification')

    # 可以只设计一个测试方法，传入不同的参数，测试不同的场景。
    def test_login(self, username=None, password=None):
        # *是解包，将2个值分别传给2个参数by，value
        self.input_text(*self.username_inout, username)
        self.input_text(*self.password_input, password)
        self.passed_verification(*self.passed_verification_el)
        self.click_element(*self.login_button)

    # 也可以每一种场景设计一个测试方法，分别测试不同的场景，比如不过滑块验证，密码错误等。
    def test_login_no_verification(self, username, password):
        self.input_text(*self.username_inout, username)
        self.input_text(*self.password_input, password)
        self.click_element(*self.login_button)

    def test_login_no_password(self, username, password):
        self.input_text(*self.username_inout, username)
        self.input_text(*self.password_input, password)
        self.passed_verification(*self.passed_verification_el)
        self.click_element(*self.login_button)

class ADDtab(BasePage):
    '''添加标签'''
    addbutton = (By.XPATH, "//span[text()=' 新增 ']/parent::button")
    addtab_button = (By.XPATH, "//input[(@placeholder='名称')]")
    tabname_input = (By.XPATH, "//input[contains(@placeholder, '请输入排序值（值越大越靠前）')]")
    save_button = (By.XPATH, "//span[contains(normalize-space(), '提交')]")

    def add_tab(self, tabname, sort):
        self.click_element(*self.addbutton)
        self.input_text(*self.addtab_button, tabname)
        self.input_text(*self.tabname_input, sort)
        self.click_element(*self.save_button)

class product(BasePage):
    '''商品管理'''
    addbutton = (By.XPATH, "//span[text()='新增分类']/parent::button")
    productname_input = (By.XPATH, "//input[(@placeholder='请输入商品名称')]")
    productenglish_input = (By.XPATH, "(//input[(@placeholder='请输入商品名称')])[2]")
    englishbutton = (By.XPATH, "//div[text()='英文']")
    productremark_input = (By.XPATH, "//textarea[(@placeholder='请输入商品描述（可以包含商品特性 规格 使用方法等内容）')]")
    productcode_input = (By.XPATH, "//input[(@placeholder='请输入分类编码，比如Facebook-fb')]")
    productsort_input = (By.XPATH, "//input[(@placeholder='请输入排序值（值越大越靠前）')]")
    save_button = (By.XPATH, "//span[(text()='提交')]/parent::button")


    def add_product(self, productname, englishname, productcode, productsort):
        self.click_element(*self.addbutton)
        self.input_text(*self.productname_input, productname)
        time.sleep(1)
        self.click_element(*self.englishbutton)
        time.sleep(1)
        self.input_text(*self.productenglish_input, englishname)
        self.input_text(*self.productcode_input, productcode)
        self.input_text(*self.productsort_input, productsort)
        self.click_element(*self.save_button)



class AddUser():
    '''添加用户'''


if __name__ == '__main__':
    print('Start')
    test = Login()
    test.test_login()
    





