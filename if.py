#if 语句
# age = 17
# if age < 18:
#     print('未成年不能上网')

# score = input("请输入成绩:")
# if score == '100':
#     print("你真棒！")
# if score == '60':
#     print(("还需要努力"))

#2.比较运算符
#== !=
# a = 100
# b = 200
# print(a>=b)

# 3.逻辑运算符
#and
# a = 100
# b = 200
# if a>50 and b>100:
#     print("666")

#or
# a = 100
# b = 200
# if a<50 or b>100:
#     print("999")

#not
# print(not a>b)

#4.三元表达式
#基本格式： 真结果 if 判断语句 else 假结果

#if-else
age = 19
# if age >= 18:
#     print("成年了")
# else:
#     print("未成年")
# print("成年了") if age >= 18 else print("未成年")

#if-elif 相当于c++的if else if
# rank = int(input("your rank:"))
#
# if rank<=3:
#     print("great")
# elif rank<=6:
#     print("not bad")
# elif rank>10:
#     print("oh no")

#if 嵌套 缩进
# have_ticket = True
# if have_ticket:
#     print("enter station")
#     price = int(input())
#     if price >= 200:
#         print("VIP")
#     else:
#         print("passenger")
# else:
#     print("can not enter station")

#while
'''
格式：
while 条件：
    循环体
    改变变量
'''
# i = 1
# sum = 0;
# while i <= 100:
#     sum = sum + i;
#     i = i + 1;
# print(sum)

#死循环
# while True:
#     print(i)

#while嵌套 缩进
# i = 1
#
# while i<=3:
#     j = 1
#     while j<=3:
#         print(f"这是第{i} {j}次循环")
#         j+=1
#     i = i + 1

#for循环(遍历取值）
'''
基本格式：
for 临时变量 in 可迭代对象（如str）：
    执行代码
    注意冒号和缩进
'''
# string = 'hello world'
# for char in string:
#     print(char)

#range()
#用来记录循环次数,相当于计数器
#range(start,stop,step)
#包前不包后
# sum = 0
# for i in range(1,101):
#     sum += i
# print(sum)

#break 和 continue只能放在循环内
# for i in range(1,5):
#     print(i)
#     if i == 3:
#         break
#
# for i in range(1,5):
#     print(i)
#     if i == 3:
#         continue
