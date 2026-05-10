from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time
from datetime import date
import os
import logging
import pandas as pd
import json
from openpyxl import load_workbook, workbook
import smtplib
from email.mime.text import MIMEText
from email.header import Header
import os
import toml

base_dir = os.path.dirname(os.path.abspath(__file__))

class PublicFunction():
    '''公共方法'''

    def __init__(self):
        # self.webdriver = webdriver.Edge()
        pass

    def get_logger(self, logname, log_level=logging.INFO):
        logger = logging.getLogger(logname)
        logger.setLevel(log_level)
        logger.propagate = False 

        if logger.handlers:
            return logger

        log_dir = os.path.join(base_dir, 'Logs')
        os.makedirs(log_dir, exist_ok=True)  # 自动创建文件夹
        log_file = os.path.join(log_dir, f"{date.today()}.log")

        handler = logging.FileHandler(log_file, encoding='utf-8')
        handler.setLevel(log_level)

        formatter = logging.Formatter(
            '%(levelname)s %(asctime)s [%(name)s:%(lineno)s]: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'  # 可选：优化时间格式
        )
        handler.setFormatter(formatter)

        # 添加handler（可选：加控制台输出handler）
        logger.addHandler(handler)
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        return logger

    def open(self, url):
        '''打开商城首页'''
        self.webdriver = webdriver.Edge()
        self.webdriver.get(url)
        self.webdriver.maximize_window()
        time.sleep(2)

    def safe_json_to_dict(self, json_str) -> dict:
    # 将JSON字符串安全转换为字典
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            self.get_logger('PublicFunction').error('JSON解析错误')
            return {}
        
    def get_test_data(self, path:str, Sheet: str, module: str, moduleValue: str, column: str) -> tuple[pd.DataFrame, list] :
        '''获取指定模块的测试用例数据'''
        LoginTestCase = pd.read_excel(f'{path}', sheet_name=f'{Sheet}') 
        df = LoginTestCase[LoginTestCase[f"{module}"] == f'{moduleValue}']  

        test_data_list = []
        for i, row in df.iterrows():
            test_data = eval(row[f'{column}'])  
            expected = eval(row['预期结果'])
            test_data_list.append((test_data, expected, row.name, row['用例ID'])) # 添加行号和用例ID到测试数据列表中
        return test_data_list

    def  workbook_save(self, path:str, sheet:str, row:int, column:int, value:str):
        '''写入并保存Excel文件'''
        try :
            wb = load_workbook(path)
        except FileExistsError as e:
            self.get_logger('PublicFunction').error(f"加载Excel文件失败，错误信息：{e}")
        ws = wb[sheet]
        ws.cell(row=row, column=column, value=value)
        wb.save(path)
        wb.close()

    def send_email(self, receiver:str, subject:str, body):
        '''发送邮件'''
        try:
            ZtestData = toml.load(os.path.join(base_dir, 'project_cfg.toml')).get('ZtestData')
            sendemail = ZtestData.get('qq_email_account')
            sendemail_password = ZtestData.get('qq_email_key')
        except FileNotFoundError as e:
            self.get_logger('PublicFunction').error(f"toml配置文件获取异常：{e}")
        message = MIMEText(body, 'plain', 'utf-8')
        message['From'] = Header(sendemail)
        message['To'] = Header(receiver)
        message['Subject'] = Header(subject, 'utf-8')
        try:
            server = smtplib.SMTP_SSL("smtp.qq.com", 465)  # QQ 邮箱 SMTP 服务器地址和端口
            server.login(sendemail, sendemail_password)
            server.sendmail(sendemail, receiver, message.as_string())
            server.quit()
            self.get_logger('PublicFunction').info("✅ 邮件发送成功！")
            return True
        except smtplib.SMTPException as e:
            self.get_logger('PublicFunction').error(f"❌ 邮件发送失败：{e}")
            return False
        
    def read_json_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data

        except FileNotFoundError:
            self.get_logger('PublicFunction').error(f"错误：找不到文件 {file_path}")
            return None
        except json.JSONDecodeError:
            self.get_logger('PublicFunction').error(f"错误：{file_path} 不是有效的 JSON 文件")
            return None
        except Exception as e:
            self.get_logger('PublicFunction').error(f"读取文件时发生未知错误：{e}")
            return None




