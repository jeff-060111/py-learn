#异常
'''
步骤：
1.创建一个Exception('xxx') xxx--异常提示信息
2.raise抛出这个对象
'''
# raise Exception('...')
# def f1():
#     raise Exception("error")
#     print('test')
# f1()

#密码长度不足，就报异常
# def log():
#     pwd = input('请输入密码：')
#     if len(pwd) >=6:
#         return "success"
#     raise Exception('error')
# try:
#     print(log())
# except Exception as e:
#     print(e)
#抛出异常，捕获异常

#模块：py文件
#1.内置模块
#random,time,os,logging 直接导入使用
#2.第三方模块
#下载：cmd窗口输入pip install 模块名
#3.自定义模块

#导入模块
#方法一：import 模块名
#调用功能：模块名.功能名
# import pytest
# print(pytest.name)
# pytest.f1()

#方法二：from ... import
#从模块中导入指定部分
# from pytest import f2
# f2()

#from 模块名 import *
# from pytest import *
# f1()
# f2()
# print(name)

#as给模块起别名
#语法：import 模块名 as 别名
# import pytest as pt
# print(pt.name)

#as给功能起别名
#from 模块名 import f1 as a,name,f2 as b

#内置全局变量 __name__
# if __name__ == "__main__"
#用于控制py文件在不同应用场景执行不同的逻辑
'''
1.__name__ == "__main__"只在当前文件执行
2.被当作模块导入 __name__ == 模块名
'''
# import pytest

#包：项目结构中的文件夹/目录
#导入包时先执行__init__.py
# import pack
# from pack import register
# register.reg()

#__all__:本质上是有关列表，元素为要导入的模块
# from pack import *
# register.reg()
# login.log()