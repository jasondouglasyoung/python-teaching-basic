 #range()的用法
for value in range(1,5):
    print(value)
    #这里结果不输出5
#也可以指定一个参数    
for value in range(6):
    print(value)
    #输出0-5的值
#使用range,list创建数字列表
numbers = list(range(1,6))
print(numbers)    
#range 里边第三个参数相当于步长
even_numbers = list(range(2,11,2))
print(even_numbers)
#或者创建任何你想要的数集
squares = []
for value in range(1,11):
    square = value ** 2
    squares.append(square)#这里是第三章涉及到的函数
print(squares)
#也有几种针对于列表的操作方法
a = min(squares)
b = max(squares)  
c = sum(squares)  
print(a+b+c)

#列表解析，就是用一行代码快速生成一个列表。
square = [value**2 for value in range (1,11)]
print(square)