# # 1.
# first={}
# first["name"]="Asha"
# first["age"]=19
# print(first)

# # 2.
# second={'name': 'Ravi', 'city': 'Pune'}
# second["city"]="Ahmedabad"
# print(second["city"])

# # 3.
# third={'item': 'pen', 'price': 10}
# third["price"]=15
# print(third)

# # 4.
# forth={'name': 'Mina'}
# forth["course"]="Python"
# print(forth)

# # 5.
# fifth={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# fifth.pop("green")
# print(fifth)

# # 6.
# sixth={'Math': 90, 'Science': 85, 'English': 88}
# for key,value in sixth.items():
#     print(f"{key}: {value}")

# # 7.
# seventh={'name': 'Arun', 'age': 20}
# print(seventh.get("city","unknown"))

# # 8.
# eight={'book': 120, 'pen': 15, 'bag': 500}
# count=0
# for value in eight.values():
#     count+=value
# print(count)

# # 9.
# nine_one={'a': 1, 'b': 2}
# nine_two={'b': 5, 'c': 3}
# nine_one.update(nine_two)
# print(nine_one)

# # 10.
# list=["apple","pear","apple","mango","pear","apple"]
# ten=dict(apple=list.count("apple"),pear=list.count("pear"),mango=list.count("mango"))
# print(ten)

# # 11.
# eleven={'Asha': 82, 'Ravi': 95, 'Mina': 88}
# highest=0
# topper=""
# for key,value in eleven.items():
#     if value>highest:
#         highest=value
#         topper=key
# print(f"{topper}: {highest}")

# # 12.
# twelve={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(twelve["Ravi"]["Science"])

# # 13.
# thirteen={'Asha': 101, 'Ravi': 102, 'Mina': 103}
# thirteen_1={}
# for key,value in thirteen.items():
#     thirteen_1[value]=key
# print(thirteen_1)

# # 14.
# forteen={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# for key,value in forteen.items():
#     if value>=60:
#         print(key)

# # 15.
# fifteen={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# grouped={}
# for key,value in fifteen.items():
#     for i in (value):
#         grouped[i]=key
#     for i,key in sorted(grouped.items()):
#         print(f"{i}: {key}")