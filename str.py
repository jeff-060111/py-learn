#1.字符串编码转换
# a = 'hello'
# print(a,type(a))
# a1 = a.encode("utf-8") #编码
# print(a1,type(a1)) #以字节为单位处理
# a2 = a1.decode() #解码
# print(a2,type(a2))

# a = "我是jeff"
# print(a,type(a))
# a1 = a.encode("utf-8") #编码
# print(a1,type(a1)) #以字节为单位处理
# a2 = a1.decode() #解码
# print(a2,type(a2))

#2.字符串常见操作
#2.1 + 字符串拼接
# print(10+10) # 20
# print('10'+'10') #1010

#2.2 * 重复输出
# print('10\t'*5)

#2.3成员运算符
#检查字符串中是否包含某个字符或多个字符
# in  not_in 返回bool值
# name = 'jeff'
# print('a' in name)
# print('e' in name)
# print('c' not in name)
# print('jf' in name)
# print('je' in name)

#2.4 下标 [] 不能越界
# name = 'jeff'
# print(name[2])
# #从右往左 -1 -2
# print(name[-3])

#2.5 切片
#截取一部分
#语法： [开始：结束：步长] 包前不包后
# id = 'jeffwan123'
# print(id[1:3])
# print(id[3:]) #三之后全部
# print(id[:6]) #6之前全部
# print(id[-1:]) # 3
# print(id[:-1]) #jeffwan12
# print(id[-1::-2])

#3.其他操作
#3.1 查找
#3.1.1find:检查某个子字符串是否在字符串中，如果在则返回子字符串开始位置下标，否则返回-1
#find(子字符串,开始位置，结束位置)
# name = 'jeffwan2131'
# print(name.find('wan')) #4
# print(name.find('wan',5)) #-1
# print(name.find('wan',1,6)) #-1 包前不包后

#3.1.2 index() 与find类似,找不到则报错
#index(子字符串,开始,结束)
# sentence = '太带派了，老铁'
# print(sentence.index('带派'))
# print(sentence.index('雨姐')) #报错

#3.2 count(): 返回某子字符串出现次数
#count(子字符串，开始，结束）
# id = 'abdasjdka1231232'
# print(id.count('a',1,3))

#3.3 判断
# startwith()
# endwith()
# print(id.startswith('abdas',0,5))
# print(id.endswith('1232'))

#3.4修改
#1.replace():替换
# replace(旧内容，新内容，替换次数)
# name = '好好休息一下，不要天天熬夜'
# print(name.replace('好',''))
# print(name.replace('天','年'))

#2.split()
# st = 'hello world'
# print(st.split('l'))

#3.lower() 转小写
# str = 'JEFF is ME'
# print(str.lower())
#
#4.upper() 大写
# str = 'hello world'
# print(str.upper())
