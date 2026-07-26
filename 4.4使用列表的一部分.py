#切片的使用，相当于截取列表的一部分
num = [value ** 2 for value in range (1,11)]
#以下格式用于返回索引
print(num[0:3])#[开始位置：结束位置：步长]
#若无索引从第一个开始
print(num[:4])
#同样适用于负索引这个原则，在这里不过多赘述
#切片的遍历
for number in num[:4]:
    print(number)
#列表的复制
my_number = num[:]#可以用这种方式复制列表
print(my_number)

    
