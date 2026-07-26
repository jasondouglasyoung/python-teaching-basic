#列表的增删查改
fruit = ["apple" , "banana" , "orange"]
print(fruit)
fruit[0] = "melon"
print(fruit)
#直接这样重新赋值变量就可以修正
#接下来讲一讲如何添加元素
fruit.append("grape")
print(fruit)
#基于此，如何用一个空列表增加元素呢？
subject = []
subject.append("math")
subject.append("history")
subject.append("chemistry")
print(subject)
#插入元素的方法：insert()
#格式：xxx.insert(序号."xxx")
subject.insert(0,"geography")
print(subject)
#删除元素：使用del语句，del xxx [num]
del subject[0]
print(subject)
#也可以用pop()方法：与del语句不同，方法pop() 删除列表末尾的元素，并让你能够接着使用它。术语弹出（pop）源自这样的类比：列表就像一个栈，而删除列表末尾的元素相当于弹出栈顶元素。
popped_subject = subject.pop()
print(subject)
print(popped_subject)#这里会打印弹出的元素
#pop也可以删除列表最后的元素
most_like = subject.pop(1)
print(f"我最喜欢的科目是{most_like.title()}")
#如果不知道序号怎么删除？可以用remove()用元素值删除
print(fruit)
fruit.remove("grape")
print(fruit)

#
