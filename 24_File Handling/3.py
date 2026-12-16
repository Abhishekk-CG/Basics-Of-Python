file=open("subjects.txt","r",encoding="utf-8")
print(file.readline().strip())
print(file.readline().strip())
file.close()