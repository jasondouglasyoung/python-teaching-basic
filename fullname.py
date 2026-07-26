first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
message = f"hello , {full_name.title()}"
print(message)
 #f的用法：按照这个格式
 #什么时候用：遇到第十行的情况的时候
print("\tpython")#制表符可以输出空格
print("\tlanguages:\npython\nc\nc++\njava\n")#和c++一样，\n是换行的意思
name = "eric"
message = f"hello , {name} ,  would you like to learn some Python today"
print(message)
print(name.title())
print(name.upper())
print(name.lower())
print("Albert Einstein once said, \“A person who never made a mistake nevertried anything new.\”")
#上一行是关于转义字符如何使用，解决了引号一类特别字符如何输出的问题
famous_person= "albert einstine"
mes = f"{famous_person}said that"
print(mes)
na = "\tgeogre\nwashington"
print(na)
favo = na.lstrip()#这一类函数讲的是如何删除空格
print(favo)
