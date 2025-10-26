#列表
#1.基本格式：列表名 = [元素1，2，3]，元素类型可各不相同
# lst = [1,'1','2','3','4','5','6','7','8','9']
# print(lst,type(lst))
# print(lst[0],type(lst[0]))
# print(lst[1],type(lst[1]))
# print(lst[1:3]) #切片
# for i in lst:
#     print(i)

#2.列表常见操作
#2.1 添加元素
#append,extend,insert
# lst = ['one', 'two', 'three']
# lst.append('four') #整体添加
# lst.extend('five') #分散添加,只能用可迭代对象
# lst.insert(1, 'six')
# print(lst)

#2.2 修改元素
#下标
# lst =[1,2,3]
# lst[2] = 'a'
# print(lst)

# 2.3 查找元素
#in not in
# lst = ['a', 'b', 'c', 'd']
# print('a' in lst)
# print('e' in lst)

#example:保存id
# while True:
#     id_list = ['Jack','John','Michael']
#     new_id = input('input your new id:')
#     if new_id in id_list:
#         print('already used')
#     else:
#         print('new id is '+new_id)
#         id_list.append(new_id)
#         break
# print(id_list)

#index,count与字符串相同

#2.4 删除元素
#del
# lst = ['a', 'b', 'c', 'd']
# # del lst #删除列表
# del lst[1] #删除元素
# print(lst)

#pop:删除指定下标元素，默认最后一个
# lst = [1,2,3,4,5]
# lst.pop()
# lst.pop(2)
# print(lst)

#remove: 根据元素删除
# lst = ['a', 'b', 'c', 'd']
# lst.remove('b') #默认删除一个
# print(lst)

#2.5 排序
#sort :将列表按特定顺序排序，默认从小到大
#reverse:倒序
# lst = [1,24,31,34,15]
# lst.sort()
# lst.reverse()
# print(lst)

#列表推导式
#格式1:[表达式 for 变量 in 列表]
# lst = [1,2,3,4,5]
# [print(i*3) for i in lst]
# [lst.append(i+5) for i in range(6)]
# print(lst)

#格式2: [表达式 for 变量 in 列表 if 条件]
#把奇数放进列表
# lst = []
# [lst.append(i) for i in range(1,9) if i%2==0]
# print(lst)

#3.列表嵌套
# lst =[1,2,3,[4,5,6],7]
# print(lst[3][1])

# lst = [1,2,3,4,5]
# print(lst[5]) error