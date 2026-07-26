#组织列表
#sort()和sorted(),永久排序和临时排序
#可以排序字符串的原理是比较unicode码和字符串长短
car = ["byd" , "honda" , "nissan" , "benz"]
car.sort()
print(car)
print(sorted(car))
print(car)

#倒着打印
car.reverse()
print(car)

#获取列表长度
print(len(car))
