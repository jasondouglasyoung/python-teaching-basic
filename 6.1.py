#今天讲一讲字典：这个是建模的重要基础
#学过c++的同学在这里会比较熟悉，因为这个字典同时有一定结构体的特点
#接下来是一个简单的示例
apple = {'color':'red' , 'price':'one'}
#到这里我们已经见到了三种括号：小括号是元组，中括号是列表，花括号是字典
#接下来看看这个怎么输出,就像查字典一样
print(apple['color'])
#字典实际上是一种键值对，在这里，color是键，red是值
newprice = apple['price']
print(f"苹果的价格为{newprice}")
#字典是一种动态的结构，这就意味着我们可以往里边添加键值对
apple['weight'] = 3 #添加的格式
print(apple)
#接下来是从创建空字典到添加键值对的全过程
banana = {}
banana['color'] = 'yellow'
banana['price'] = 2
banana['wieght'] = 3
banana['length'] = 4
print(banana)
#如何删除键值对：del语句
del banana['length']
print(banana)
#以上的字典聚焦于一个对象的多个属性，那么如果是类似的对象应该怎么用呢？
#想一想现实生活中的字典怎么用
favo_fruit = {
    'anna' : 'apple',
    'ben' : 'banana',
    'hans' : 'melon'
}
print(favo_fruit)
anna_fruit = favo_fruit['anna']
print(anna_fruit)
#有没有别的办法访问字典的值呢？有的兄弟，有的：使用get()
#get()存在两个参数，分工类似于这样：get('想要返回参数的键','没这个参数返回什么')
jason_favo = favo_fruit.get('jason' , 'no values here')
print(jason_favo)

#同样，作为一个数据结构，字典也是可以使用for遍历的
for k ,v in favo_fruit.items():
    print(f"\nkey:{k}")
    print(f"value:{v}")
#items()是同时遍历访问键和值
for k in favo_fruit.keys():
    print(f"\nkey:{k}")
#keys()是遍历访问所有键
for v in favo_fruit.values():
    print(f"\nvalue:{v}")
#values()是遍历访问所有值
#其实也不只是遍历，其他情况也可以这样用
if 'eric' not in favo_fruit.keys():
    print("eric is not here")
#现在我们回想一下字典的设计：按照首字母排序
# python字典可不可以这样呢？sorted()就是这样的
for k in sorted(favo_fruit):
    print(k)
 
#这个输出是按照首字母，但实质上是按照unicode排序
# 如果键是数字，则是比大小，从小到大
#接下来讲一讲集合：数学上的集合要求元素无重复，python的set也一样，使用set可以排除重复值
favo_fruit['eric'] = 'apple'
for v in set(favo_fruit.values()):
    print(v)      
#去掉了重复的apple这个值

#有时候，需要将一系列字典存储在列表中，或将列表作为值存储在字典中，这称为嵌套
#先看一看列表如何存储字典
fruit = []
for i in range (10):
    new_fruit = {
        'size':1,
        'price':2
    }
    fruit.append(new_fruit)
for i in fruit[:5]:
    print(i)
#如果我们希望更改一个值，应该怎么办呢？
#选定列表元素->选定字典的键->修改
fruit[1]['size'] = 10
print(fruit[1])
#那如果是批量修改呢？可以结合之前的切片
for i in fruit [3:5]:
    if i['size'] == 1:
        i['size'] = 114
    
print(fruit) 

#接下来看看字典中怎么存储列表
pizza = { 
      'crust': 'thick', 
      'toppings': ['mushrooms', 'extra cheese'], 
      } 
 
print(pizza)

#接下来是最后一种：字典嵌套字典
users = { 
      'aeinstein': { 
          'first': 'albert', 
          'last': 'einstein', 
          'location': 'princeton', 
          }, 
 
      'mcurie': { 
          'first': 'marie', 
          'last': 'curie', 
          'location': 'paris', 
          }, 
 
      } 

for username, user_info in users.items(): 
     print(f"\nUsername: {username}") 
     full_name = f"{user_info['first']} {user_info['last']}" 
     location = user_info['location']
 
    