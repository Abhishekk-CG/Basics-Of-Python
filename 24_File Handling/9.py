with open("source.txt","r",encoding="utf-8") as file:
    for line in file:
        file1=open("Destination.txt","a",encoding="utf-8")
        file1.write(line)
        

