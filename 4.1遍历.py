#不论是什么语言，遍历这个词的意思都是不变的：按照某种顺序，把一个数据结构中的元素一个一个访问一遍
fruit = ['mango' , 'apple' , 'banana']
for fruits in fruit:#for a in b
    print(fruits)#print(a)

for fruits in fruit:
    print(f"{fruits.title()},i really love it")#注意这里的变量名
    print(f"so i need some {fruits.title()}")

#摆脱循环的方式是不缩进
print("goodbye")