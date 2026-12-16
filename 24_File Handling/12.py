file=open("raw.txt","r",encoding="utf-8")
for line in file:
    if line.strip():
        file1=open("clean.txt","a",encoding="utf-8")
        file1.write(line)
