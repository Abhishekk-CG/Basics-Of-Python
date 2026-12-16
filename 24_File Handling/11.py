file=open("numbers.txt","r",encoding="utf-8")
for number in file:
    if number.strip():
        if int(number)%2==0:
            file1=open("even.txt","a",encoding="utf-8")
            file1.write(number)
        else:
            file2=open("odd.txt","a",encoding="utf-8")
            file2.write(number)