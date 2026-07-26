#这篇文章主要讲一讲输入与while循环
#首先是控制输入的两种方式：input()和int()
#input()是负责文本的输入
name = input("enter your name")#这个括号里是给用户的提示
print(f"hello,{name}")
#int()是负责数字的输入
#这个要和input()结合使用，这个负责把input的内容转化成数值
age = int(input("enter your age"))
print(f"you are {age} years old")
#接下来补充一个算法题经常用到的符号：%，这个是求余数用的
num = int(input("enter a number"))
if num % 2 == 0:
    print("这是个偶数")
else:
    print("这是个奇数") 
#让我们看看while循环
#for 循环用于针对集合中的每个元素都执行一个代码块，而while 循环则不断运行，直到指定的条件不满足为止。       
temp = 1
while temp <= 5:
    print(temp)
    temp += 1
#这就可以和上边的输入结合，比如，判断用户输入什么的时候退出
prompt = "\nenter sth and i will repeat"
prompt +=  "enter quit to end"
message = ''
while message != 'quit':
    message = input(prompt)
    if message != 'quit':
        print (message)

#接下来看一看标志的使用，这实际上是布尔值的使用
prompt1 = "\nenter sth and i will repeat"
prompt1 +=  "enter quit to end"
message1 = ''
flag = True
while  flag:#直接用这个的布尔值作为判断的依据
    message1 = input(prompt1)
    if message1 == 'quit':
        flag = False    
    else:
        print(message1)
#或者直接用break退出循环
prompt2 = 'enter a number'
while True:
    num0 = input(prompt2)

    if num0 == 'quit':
        break
    else:
        print(num0)
#接下来看一下countinue：这个是跳过，而非停止
for i in range(5):
    if i == 2:#意思就是i为2的时候直接跳过不执行
        continue

    print(i)
#while也可以用到列表和字典里边 
 

# 1. 使用索引遍历列表
numbers = [10, 20, 30, 40, 50]
i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1


# 2. 使用while处理列表中的元素
unprocessed_numbers = [1, 2, 3, 4, 5]
processed_numbers = []

while unprocessed_numbers:
    current_number = unprocessed_numbers.pop()
    print(f"正在处理数字：{current_number}")
    processed_numbers.append(current_number)

print("处理结果：", processed_numbers)


# 3. 使用while向字典中录入数据
responses = {}

while True:
    name = input("请输入你的名字：")
    answer = input("请输入你喜欢的编程语言：")

    responses[name] = answer

    repeat = input("是否继续录入？输入yes继续，输入no退出：")

    if repeat == "no":
        break

print("调查结果如下：")

for name, answer in responses.items():
    print(f"{name}喜欢{answer}")           