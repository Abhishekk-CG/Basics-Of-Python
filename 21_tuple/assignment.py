# 1.
first=(1,2,3,4,5)
print(first)

# 2.
second=("Abhishek",21,"Purnea")
print(second)

# 3.
third=("Apple","Banana","guava","orange","lichi","Mango")
print(third[0])
print(third[2])
print(third[-1])

# 4.
forth=[1,2,3,4,5,6,7,8,9,10]
print(forth[2:7])

# 5.
fifth=[1,2,3,4,5,6,7,8,9,10]
print(fifth[::-1])

# 6.
sixth_one=(1,2,3,4,5)
sixth_two=(6,7,8,9,10)
print(sixth_one+sixth_two)

# 7.
seventh=(1,2,3,4)
print(seventh*3)

# 8.
eighth=(10,20,30,40,50)
print(50 in eighth)

# 9.
nineth=(10,20,10,10)
print(nineth.count(10))

# 10.
lar=0
high=0
count=0
tenth=(1,2,3,4,5)
for numbers in tenth:
    sort=sorted(tenth)
    count+=numbers
    if high>numbers:
        high=numbers
print(tenth[0])
print(high)
print(count)

# 11.
eleventh=(1,2,3,4,5)
for number in eleventh:
    print(numbers)

# 12.
twelveth=1,
print(type(twelveth))

# 13.

# 14.
forteenth=("Abhishek",21,89)
one,two,three=forteenth
print(one,two,three)

# 15.
a=10
b=20
a,b=b,a
print("A = ",a)
print("B = ",b)