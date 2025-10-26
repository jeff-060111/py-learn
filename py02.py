#1.类型转换
#1.1 int():只能转换纯数字组成的字符串或浮点
#float -> int 保留整数部分
# a = -1.2
# b = int(a)
# print(b,type(b)) # -1

#str -> int
# a = '123'
# b = int(a)
# print(b,type(b))

#1.2 float()
# print(float(11))
# print(float(-12.3))

#1.3 str() 任何类型都可
# num = 123.4560
# st = str(num) #会去除小数部分末尾0
# print(st)

# 1.4 eval() 执行运算并返回运算值
# print(eval('10+10'))
#eval()可以实现list,dict,tuple,str的相互转换
#str -> list
# st1 ='[1,3,5]'
# lst =eval(st1)
# print(lst,type(lst))
#
# #str -> dict
# str = '{"name":"jeff"}'
# dic =eval(str)
# print(dic)

#1.5 list() 将可迭代对象转换为列表
# str,tuple,set,dict
# str -> list
# print(list("ggeg"))

#tuple
# print(list((1,23,42)))

#dict
# print(list({"name":"jeff"}))

#2，深浅拷贝
#2.1 赋值:完全共享资源，一个改变另外一个也会改变
# l1 = [1, 2, 3]
# l2 = l1
# l2.append(4)
# print(l1,id(l1))
# print(l2,id(l2))


#2.2 浅拷贝（数据半共享
#会创建新对象，拷贝第一层数据，嵌套层会指向原来的地址
# import copy #导入copy模块
# l1 = [1, 2, 3,[4,5,6]]
# l2 = copy.copy(l1)
# l2.append(7)
# print('l1',l1,id(l1))
# print('l2',l2,id(l2))#地址不同
# l2[3].append(8)
# print('l1[3]',l1[3],id(l1[3]))
# print('l2[3]',l2[3],id(l2[3]))#内层地址相同

#2.3 深拷贝（数据完全不共享）
# import copy #导入copy模块
# l1 = [1, 2, 3,[4,5,6]]
# l2 = copy.deepcopy(l1)
# l2.append(7)
# print('l1',l1,id(l1))
# print('l2',l2,id(l2))#地址不同
# l2[3].append(8)
# print('l1[3]',l1[3],id(l1[3]))
# print('l2[3]',l2[3],id(l2[3]))#内层地址相同

#3.可变类型 list set dict
#值可修改，内存地址不变
# l1 = [1, 2, 3,4,5,6]
# print('l1',l1,id(l1))
# l1.append(7)
# print('l1',l1,id(l1))

# 4.不可变类型 int bool float complex str tuple
#不能修改，修改后生成新的值，分配新的空间
# n = 1
# print(id(n))
# n = 2
# print(id(n))

# n = 1
# print(id(n))
# n +=1
# print(id(n))

# str = 'hello'
# print(id(str))
# str = 'jeff'
# print(id(str))