#函数
'''
基本格式
1.定义 函数名（）
def 函数名（）:
    函数体
2.调用函数
函数名
'''
# def login():
#     print('load in')
# login()
# def say_hello():
#     print("hello")
# say_hello()

#2.返回值 return
# def buy():
#     return '666','dsad'
# print(buy())
#返回值
#1个，none，元组

#3.参数
#3.1 def add(a,b):
#     return a+b
# print(add(1,2))

#3.2 可变参数：传入值数量可变
#格式：def func(*args):以元组形式接收
# def func(*args):
#     print(args)
# func(1,2,'hello')

#3.3 关键词参数
#格式： def func(**kwargs) 字典形式
# def func2(**args):
#     print(args)
#     print(type(args))
# func2(a=1,b =2)

#4.函数嵌套
#4.1 嵌套调用
# def study():
#     print('study')
# def course():
#     study()
#     print('course')
# course()

#4.2 嵌套定义
# def study():
#     print('study')
#     def course():
#         print('course')
#     course()
# study()