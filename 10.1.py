#针对所有的面对对象的语言，类型与对象是非常重要与实用的一环
#接下来让我们先创建一个类
class Dog:
    def __init__(self , name , age):#这里包含了三个形参，__inif__这个方法是对于对象的初始化,注意这里有两个下划线
        self.name = name
        self.age = age

    def sit(self):
        print(f"{self.name} is now sitting")

    def roll_over(self):
        print(f"{self.name}rolled over")
#接下来看看怎么使用这个类
my_dog = Dog('willie' , 6)
print(my_dog.name)
print(my_dog.age)
#接下来看一看怎么调用方法
my_dog.sit()
my_dog.roll_over()
#接下来看一看类和实例
class Car:
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0#这个相当于指定一个初始值
    def get_descriptive_name(self):
        long_name = f"{self.year}{self.make}{self.model}"
        return long_name.title()#这个函数用来直接返回相关的信息
    def read_odometer(self):
        print(f"此车已行驶{self.odometer_reading}米")
    def update_odometer(self , mileage):
        self.odometer_reading = mileage #对，这个就是下边这个内置方法  
    def increment_odometer(self,miles):
        self.odometer_reading += miles#这就是下面提到的递增的方法     
mn_car = Car('audi' , 'a4' , 2026)
print(mn_car.get_descriptive_name()) 
mn_car.read_odometer()
#接下来我们的重心放在对于这个值的研究
#先来看看这个值怎么修改
# 先试试直接修改
mn_car.odometer_reading = 23#就像修改一个变量一样
mn_car.read_odometer()
#再看看内置到类型里的修改方法，下面是直接地使用，可以从上边类型找找对应       
mn_car.update_odometer(23) 
mn_car.read_odometer() 
#现实世界的值不只有静态值，还有动态值，有没有什么办法使之递增呢？
mn_car.increment_odometer(100)
mn_car.read_odometer()#100这个值就直接通过这个方法加上去了
#类的一个重要功能就是继承
#一个类继承另一个类时，将自动获得另一个类的所有属性和方法。原有的类称为父类，而新类称为子类 。
class Elec_car(Car):#就像这样，电车获得了车这个类的所有属性与功能
    #接下来这一步需要注意，如果子类没有自己的新属性，就不需要再初始化，不过考虑到讲解，我们再初始化一次
    def __init__(self,make,model,year):
        super().__init__(make,model,year)#这句话旨在调用原有的属性
        self.battery_size = 75#这里就添加了一个新属性
    def des_battery(self):
        print(f"This car has a {self.battery_size}kWh battery.")
    #电车没有油箱，这就需要我们重新写一下父类
    def gastank(self):
        print('此车无油箱')        
byd = Elec_car('byd' , 'qin' , 2026)
print(byd.get_descriptive_name())
byd. des_battery() 

#最后我们再提一嘴模块导入的事情
#如果你要导入单个类： from 模块文件名 import 类名 （如果是多个类就写多个类名，用逗号隔开）
#如果希望导入这个模块里的所有类：from 模块文件名 import *
# 类的别名也可以使用as ：from xxx import xxx as xxx 

#快速上手系列之python篇，堂堂完结！
#感谢阅读☆*: .｡. o(≧▽≦)o .｡.:*☆完结撒花
#敬请期待jupyter版与后续数据分析/数据结构与算法的快速上手指南