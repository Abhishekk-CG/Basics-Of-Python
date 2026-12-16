list=[]
file=open("colors.txt","r",encoding="utf-8")
list.append((file.readline()))
list.append((file.readline()))
list.append((file.readline()))
file.close()
print(list)