#4-10
num = [value ** 2 for value in range (1,10)]
print("The first three items in the list are:")
num_1 = num[0:3]
for i in num_1:
    print(i)
print("Three items from the middle of the list are:")
num_2 = num[3:6]
for i in num_2:
    print(i)
print(" The last three items in the list are:")
num_3 = num[6:9]
for i in num_3:
    print(i)        

#4-11
pizzas = ['mozolira' , 'americano' , 'hawaii']
for pizza in pizzas:
    print(f"i like {pizza.title()} pizza")
print("i really love it")
friend_pizzas = pizzas[:]
pizzas.append('naples') 
friend_pizzas.append('naples')
print("“My favorite pizzas are:") 
for i in pizzas:
    print(i)
print(" “My friend'sfavorite pizzas are:") 
for i in friend_pizzas:
    print(i)
#4-12
      