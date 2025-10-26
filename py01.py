#python是面向对象的解释型高级编辑语言
# print("hello sixstar")
#运行py文件，右键点击代码空白处

#bug
# print("123")
#print要顶格写,且字母要加引号
# print("123")
# print(234)
#两个print不能写在同一行，syntax为语法报错

#设置断点
# print(123)
# print(234)
# print(345) #输出345
'''
多行注释，三对单/双引号
'''

#输出函数print()
# print("哈哈","嘿嘿嘿","666",sep="?",end=".")
#输出多个值或者多句话用,用sep隔开
#end设置结尾，默认换行符\n
# print("hello")

#变量名 = 值 （=两边空格是为了美观和规范）
# num1 = 3
# num2 = 10
# total = num1 + num2
# print(num1,num2,total)

# a = 666
# b = a
# print(b)

# a=1
# print(a)
# a=0.1
# print(a)

# (user) = 1
# print(user)
#标识符在括号里不会报错
#
# user_name = 'jeff'
# user_name = user_name.upper()
# user_name = "jeff"
# print(user_name)

#数值类型
#1.int
# num = 1
#检测数据类型的方法 type()
# print(type(num))

#2.float
# num = 1.5
# print(type(num))

#3.bool,True和False严格区分大小写
#布尔值可看作整型
# num1 = True
# num2 = False
# print(type(num1))
# print(num1+num2)
# print(True+3)

#4.complex
#固定写法：z = a + bj(只能是j)
# com1 = 1 + 2j
# com2 = 3 - 4j
# print(com1*com2)

#字符串str
#需要引号，单双皆可，多行内容也可以用三引号
# name = 'jerry'
# print(name)
# print(type(name))
# setence = '''hello
# 我是Jerry'''
# print(setence)
# print(type(setence))

#格式化输出
#占位符
#1. %s 字符串
# name = 'jerry'
# print("我的名字：",name)
# print("我的名字：%s" % name)

#2.%d
# age = 18
# name = "jeff"
# print("我的名字：%s, 年龄：%d" % (name, age))
#多输出加括号

#%nd
#为数字设置n位数,不足前面补空白,多了不影响
# a = 1234
# print("%3d" % a)#输出1234
# print("%5d" % a)#输出 1234
# print("%8d" % a)#输出    1234

# print("%05d" % a) #位数不足前面加0
# print("%03d" % a)

#4.%f 浮点数
# a = 14.2345556
# print("%f" % a) #默认后六位小数，四舍五入
# print("%.2f" % a)# .n设置位数
# print("%.8f" % a)# 超出会加0

#%%
# print("我是%%的%%" % ())#输出”我是%的%“

#f格式化
#格式：”{表达式}“
# name = "jeff"
# age = 19
# print("我的名字是{name}，我今年{age}岁了")
# print(f"我的名字是{name}，我今年{age}岁了")
'''  
输出 ”
我的名字是{name}，我今年{age}岁了
我的名字是jeff，我今年19岁了“  
'''

#算数运算符
#优先级 ** > *,/,//,% > +,-

#/的商一定是浮点数
# a=1/1
# print(a)
# print(type(a))

#//取整,向下取整(r若有浮点数，结果也是浮点数
# print(5.0//2) #2.0
# print(-5//2) # 得-3
# print(5//2) #得2

#* *幂
# print(5**2)

#input()输入函数
# name = input("请输入姓名：") #prompt是提示,回车取消
# print(name)
# pwd = input("密码:")
# print(pwd)

#转义字符
#1. \t制表符，缩进
# print('姓名\t年龄')

#2. \n换行符，将当前位置移动至下一行开头
# print()
# print('great\nnice')

#3. \r回车 将当前位置移动至本行开头
# print('123\r666')

#4. \\反斜杠
# print('123\\666')
# print(r'111\\34') #r取消转义,输出111\\34