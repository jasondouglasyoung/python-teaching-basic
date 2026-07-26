#元组就是元素不可以改变的列表，用圆括号而非方括号定义
#元组也可像下面一样遍历
dimensions = (20,10)
for i in dimensions:
    print(i)
#注意：如果你的元组只有一个元素，你应当这样带着逗号定义：
my_T = (3,)
print(my_T)
#虽然元组是不可以更改的，但是存储元组的变量可以被重新赋值，就像下面这样：
dimensions = (10,20)
for i in dimensions:
    print(i)