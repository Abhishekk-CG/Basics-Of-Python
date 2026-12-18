file=open("marks.txt","r",encoding="utf-8")
total=0
count=0
for marks in file:
    total+=int(marks)
    count+=1
print(f"Total: {total}")
print(f"Average: {total/count}%")