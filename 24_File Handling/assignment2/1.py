import csv
with open("student.csv","r",encoding="utf-8",newline="")as file:
    reader=csv.reader(file)
    for row in reader:
        if "name" in row:
            continue
        print(row)