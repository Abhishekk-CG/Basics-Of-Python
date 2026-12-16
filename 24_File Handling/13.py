file=open("message.txt","r",encoding="utf-8")
count=0
for line in file:
    for word in line.split():
        if word == "Python":
            count+=1
print(f"Occurence: {count}")