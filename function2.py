#global 将变量声明为全局变量
# a = 100
# def f1():
#     print(a)
# def f2():
#     global a
#     a = 10
#     print(a)
# f1()
# f2()

# def test1():
#     global st
#     st = 'test'
# test1()
# print(st)

#nonlocal 声明为外层函数（非全局),只会改变上一层
# a = 10
# def out():
#     a = 5 #局部变量
#     print(a)
#     def inner():
#         nonlocal a
#         a = 20
#         print(a)
#     inner()
#     print(a)
# out()

#匿名函数
#基本语法：函数名 = lambda 形参 ： 返回值
#调用： 结果 = 函数名(实参）
# add = lambda a,b:a+b
# print(add(1,3))

#lambda参数形式
#1.无参数
# f1 = lambda : '666'
# print(f1())

#2.一个参数
# f2 = lambda name:name
# print(f2('jeff'))

#3.默认参数

# f3 = lambda *args:args
# print(f3('123','3232'))

#lambda结合if判断
# a = 5
# b = 6
# print("a<b") if a<b else print('a>b')
# comp = lambda a,b : 'a<b'  if a<b else 'a>b'

#内置函数
#查看所有内置函数
# import builtins
# print(dir(builtins))

#1.abs()返回绝对值
# print(abs(-1))

#2.sum()求和 要放可迭代对象，且内容为数字
# print(sum((1,2,3)))
# print(sum([1,3,5]))

#3.min() max()
# print(min(1,3,5))
# print(max(1,53,52))

#4.zip():将可迭代对象作为参数，将对象中的元素打包成一个个元组
# l1 = [1,2,3]
# l2 = ['a','2']
# l3 = {1,'1'}
# print(zip(l1,l2,l3))
#取出元组
#方法一，for循环
# for i in zip(l1,l2,l3):
#     print(i)

#方法2，转换成列表打印
# print(list(zip(l1,l2,l3)))

#5.map() 可以对可迭代对象中的每一个元素进行映射，分别去执行
#map(func,iter):func--自己定义的函数，iter--要放进去的迭代对象
# lst = [1,2,3]
# def f1(x):
#     return x*x;
# mp = map(f1,lst)
# print(mp)

# for i in mp:
#     print(i)

# print(list(mp))

#6.reduce():先将对象中的两个元素取出，计算出一个值然后保存，接下来把这个计算值与第三个进行计算
#需要先导入包
# from functools import  reduce
#reduce(function,sequence) #function--必须是有两个参数的函数，sequence --可迭代对象

#拆包
#含义：对于函数中的多个返回数据，去掉元组，列表或者字典，直接获取里面数据的过程
# tua = (1,2,3,4)
# print(tua)
#方法一
# a,b,c,d = tua
# print(a,b,c,d)

#方法二
# a,*b = tua
# print(a,b)