 #p3-4,5,6
member = ["anna" , "john" , "ben"]
print(member)
print(f"{member[2]}不能来")
member[2] = "kris"
print("我找到一个更大的桌子")
member.insert(0,"ann")
member.insert(1,"hans")
member.append("huss")
print(f"welcome to here,{member}")
print("只有两个人能来")
mem_1 = member.pop()
print(f"很抱歉你不能来，{mem_1}")
mem_2 = member.pop()
print(f"很抱歉你不能来，{mem_2}")
mem_3 = member.pop()
print(f"很抱歉你不能来，{mem_3}")
mem_4 = member.pop()
print(f"很抱歉你不能来，{mem_4}")
print(f"你能来，{member[0]}")
print(f"你能来，{member[1]}")
del member[1]
del member[0]#特别注意这里删除列表的先后顺序
print(member)