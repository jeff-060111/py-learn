#字典
#1.基本格式: 字典名 = {键1:值1,键2:值2...}
# dic = {'name':'jeff', 'age':18}
# print(type(dic))
#键有唯一性,但是值可重复
# dic = {'name':'jeff','name':'jack'}#不会报错,但是值会被覆盖
# print(dic)#输出{'name': 'jack'}

#2.常见操作
#2.1 查看元素
#变量名[键名]
# dic = {'name':'zhangsan','age':18}
# print(dic['name'])
# print(dic['age'])
# #变量名.get(键名)
# print(dic.get('age'))
# print(dic.get('id','不存在'))#没有键名返回默认值

#2.2 修改元素
#变量名[键名] = 值 存在则修改,不存在则新增
# dic = {'name':'jack','age':25,'gender':'male'}
# dic['age'] = 18
# dic['id'] = 'wwj'
# print(dic)

#2.3 删除元素
#del
# dic = {'name':'jack','age':25,'gender':'male'}
# del dic['age']
# del dic #报错
# print(dic)

#clear():清空字典,但是保留字典
# dic = {'name':"jack",'age':18}
# dic.clear()
# print(dic)

#pop() 删除指定键值对,键不存在就报错
# dic = {'name':"jack",'age':18}
# dic.pop('age')
# print(dic)

#2.4 len()求长度
# dic = {'name':"jack",'age':18}
# print(len(dic)) #输出2

#2.5 keys()返回字典里所有键名
# dic = {'name':"jack",'age':18}
# print(dic.keys())#dict_keys(['name', 'age'])
# for 循环也只取出键名
# for i in dic:
#     print(i)

#2.6 values()返回字典所有值
# dic = {'name':"jack",'age':18}
# print(dic.values())
# for i in dic.values():
#     print(i)

# 2.7 items()键值对,元组形式
# dic = {'name':"jack",'age':18}
# print(dic.items())


