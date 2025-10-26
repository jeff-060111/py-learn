#元组
#1.基本格式: 元组名 = (元素)
# tua = (1,'a',3)
# print(tua)
# tua2 = (1,) #若只有一个元素需要逗号.否则返回唯一元素的数据类型
# print(type(tua2))

#2.与列表区别
#   1.只有一个元素需要逗号.否则返回唯一元素的数据类型
#   2.只支持查询,不支持增删改操作
# tua = (1, 2, 3)
# lst[1] = 'a' 报错

# tua = (1, 2, 3, 4, 5)
# print(tua[2]) #输出3

#count(),index(),len()与列表相同
# tua = (1, 2, 3)
# print(tua.index(2))
# print(tua.count(3))
# print(len(tua))

#3.应用
#函数参数和返回值
#格式化输出的()实际上就是一个元组
# name = 'john'
# age = 23
# print('%s的年龄是%d岁' % (name, age))