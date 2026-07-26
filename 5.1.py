#if语句实际上是一种条件判断，返回的值是true/false，可以理解成绊雷的引线（
#最简单的形式是这样的：
#if conditional_test: 
   # do something 
cars = ['audi' , 'byd' , 'honda' , 'toyota']
for i in cars:
    if i == 'byd':#注意这里是两个等于号，这才是条件判断用的等于，一个是赋值
        print(i.upper())
    
    else:#别忘了冒号
        print(i.title())#别忘了缩进

#接下来是不等于（！=）的示范
fruit = 'apple'
if fruit != 'banana':
    print('false')
#接下来讲一讲条件测试
car = 'bmw'
car == 'bmw'#这里实际上已经完成了一次条件测试并输出为true，但是不会有输出，如果想要输出需要用print（）
#可以比较字符串，数值，等等
score = 85

print(score == 85)   # True
print(score != 60)   # True
print(score > 90)    # False
print(score >= 80)   # True
#接下来是如何检查多个条件：使用and和or
# and本质上是与的逻辑：需要满足所有条件
age1 = 10
age2 = 20
if age1 == 10 and age2 == 20:#为了改善可读性，你还可以这样写：if (age1 == 10) and (age2 == 20),也就是给条件加上括号
    print("true")
else:
    print("false")   

# or本质上是或的逻辑：需要满足条件之一
age3 = 30
age4 = 40
if age3 == 20 or age4 == 40:
   print("true")
else:
    print("false")
#接下来是条件测试与列表的结合
# 使用in可以检查一个值是否在列表之中
# 使用not in 可以检查其是否不在列表中
num = [i ** 2 for i in range(1,10)]
i = 1
o = 4
if i in num:
    print("true")
else:
    print("false")
if o not in num:
     print("true")
else:
    print("false")               
#我们在上边已经接触了最基本的if结构和if-else结构，前者是一个绊雷，碰到线就会炸，后者则是碰到线会炸，碰不到线会有另一种反应，也就是else
#如果一个条件情况不止两种（注意只一个不是多个），就需要　if-elif-else 这个结构了
age = 12
if age == 12:
    print('true')
elif age > 12:
    print('big')
else:
    print('small') 
#但是实际上，在这个结构中，else可以根据实际情况做省略
age1 = 12
if age1 < 4:
    price = 0
elif age1 < 18:
    price = 25
elif age1 < 65:
    price = 40
elif age >= 65:
    price = 20
print(f"Your admission cost is ${price}.")
#但是有一点要注意：一个if结构不用or或and只能检查一个条件的状态，如果涉及到多个条件，应当使用多个if结构
num1 = [i**2 for i in range(1,10)]
if 3 in num1:
    print('true')
if 1 in num1:
    print('false') 
#接下来是if与列表的结合
#接下来这个示例包含着遍历的思想，逐个访问直到找到
num2 = [i ** 2 for i in range(1,10)]
for i in num2:
    if i == 81:
        print('81 is here!')
    else:
        print('81 is not here')
#如何确认列表是否为空？看下面的例子
num3 = []
if num3:
    for i in num3:
        print(i)
else:
    print("are you sure?")

#接下来看看面对多个列表怎么操作
#这个有点类似于嵌套的意思
num4 = [i*3 for i in (1,10)]
num5 = [i**2 for i in (1,10)]
for i in num4:
    if i in num5:
        print('true')
    else:
        print('false')    