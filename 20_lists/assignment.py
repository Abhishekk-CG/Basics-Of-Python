# 1.
list=[1,2,3,4,5]
print(list[0])
print(list[-1])

# 2.
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
names[1]="Alice"
print(names)

# 3.
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
for name in names:
    print(name)

# 4.
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
names.append("Abhishek")
names.insert(1,"Govind")
names.extend(["Apple","Ball"])

# 5
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
names.remove("Abhinav")
names.pop(-2)

# 6.
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
print("Abhi" in names)

# 7.
names=["Abhinav","Abhinsh","Abhijeet","Abhi","darsh"]
print(len(names))

# 8.
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[0:6])

# 9.
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[1::2])

# 10.
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[::-1])

# 11.
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[1][1])

# 12.
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end=" ")
    print()

# 13., #14.
matrix=[
    [1,2],
    [4,5],
]
sum=0
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        sum+=matrix[i][j]
print(sum)