import requests 
from project_tools import PublicFunction 

# 这是一个示例文件，展示了如何编写API测试用例和接口调用方法。实际项目中需要根据具体的接口文档和业务需求进行编写。

#用户登录模块
class project_login:

    def __init__(self):
        self.pf = PublicFunction()
        self.timeout = 10

    def get_token(self, url, data):
        try:
            response = requests.post(url=url, json=data, timeout=self.timeout)
            self.pf.get_logger('project_API').info(
                f"url:{url}\n请求数据：{data}\n响应结果：{response.json() if response else '无响应'}"
            )
            return response.json().get('token') if response and response.status_code == 200 else None

        except Exception as e:
            self.pf.get_logger('project_API').error(
                f"登录请求异常：{e}\nurl:{url}\n请求数据：{data}\n响应结果：{response.json() if response else '无响应'}"
            )
            return None

    def login(self, url, data):

        try:
            response = requests.post(url=url, json=data, timeout=self.timeout)
            self.pf.get_logger('project_API').info(
                f"url:{url}\n请求数据：{data}\n响应结果：{response.json() if response.json() else '无响应'}"
            )
            return response

        except Exception as e:
            self.pf.get_logger('project_API').error(
                f"登录请求异常：{e}\nurl:{url}\n请求数据：{data}\n响应结果：{response.json() if response.json() else '无响应'}"
            )
            return None

# 用户管理模块    
class project_user_manage:

    def __init__(self):
        self.pf = PublicFunction()
        self.timeout = 10

    def srearch_user(self, url, data, headers):
        try:
            response = requests.get(url=url, json=data, headers=headers, timeout=self.timeout)
            self.pf.get_logger('project_API').info(
                f"url:{url}\n请求数据：{data}\n响应结果：{response.json() if response else '无响应'}"
            )
            return response

        except ValueError:
            self.pf.get_logger('project_API').error(f"搜索用户请求返回非JSON格式，状态码：{response.status_code}，响应内容：{response.text}")
            return None            

    def add_user(self, url, json_data=None,  headers=None):
        try:
            response = requests.post(url=url, json=json_data, headers=headers, timeout=self.timeout)
            self.pf.get_logger('project_API').info(
                f"url:{url}\n请求数据：{json_data}\n响应结果：{response.json() if response else '无响应'}"
            )
            return response
        
        except Exception as e:
            self.pf.get_logger('project_API').error(f"新增用户请求异常，错误信息：{e}")
            return None

    def edit_user():
        pass


if __name__ == '__main__':
    # 这里可以进行简单的接口测试，或者者编写一个独立的测试文件来调用这些接口方法进行测试。
    pass
