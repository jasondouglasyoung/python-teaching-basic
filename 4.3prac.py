#4-3
for value in range(1,21):
    print(value)

#4-4,4-5
num = list(range(1,1000001))
for value in num :
    print(value)
print(min(num))
print(max(num))
print(sum(num)) 

#4-6
nums = list(range(1,21,2))
for numb in nums:
    print(numb)

#4-7
nu = list(range(3,31,3))
for n in nu:
    print(n) 

#4-8
cubic = []
for va in range(1,11):
    cu = va ** 3
    cubic.append(cu)
for cu in cubic:
    print(cu)
#4-9
cube = [i**3 for i in range(1,11)]
print(cube)