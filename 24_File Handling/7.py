with open("story.txt","r",encoding="utf-8") as file:
    count=0
    for line in file:
        for word in line.split():
            count+=1
print(count)