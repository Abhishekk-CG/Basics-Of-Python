# # 1.
# count=0
# def greet(message,n):
#     global count
#     if n==count:
#         return
#     print(message)
#     count+=1
#     greet(message,n)
# greet("hello",4)

# # 2.
# count=0
# def even(n):
#     global count
#     if n==count:
#         print(count)
#         return
#     print(count)
#     count+=2
#     even(n)
# even(10)
    
# # 3.
# sum=0
# count=1
# def odd_sum(n):
#     global sum
#     global count
#     if n==count:
#         sum+=count
#         print(sum)
#         return
#     sum+=count
#     count+=2
#     odd_sum(n)
# odd_sum(7)

# # 4.
# digit=0
# count=0
# def counter(number,target):
#     global digit
#     global count
#     if number==0:
#         print(count)
#         return
#     digit=number%10
#     if digit==target:
#         count+=1
#     number=number//10
#     counter(number,target)
# counter(52525,2)

# # 5.
# product=1
# def digit_product(n):
#     global product
#     if n==0:
#         print(product)
#         return
#     product*=n%10
#     n=n//10
#     digit_product(n)
# digit_product(234)

# # 6.
# digit=0
# def first_digit(n):
#     global digit
#     if n==0:
#         print(digit)
#         return
#     digit=n%10
#     n=n//10
#     first_digit(n)
# first_digit(1234)

# # 7.
# digit=0
# def checker_fn(number,target):
#     global digit
#     value=False
#     if number==0:
#         print(value)
#         return
#     digit=number%10
#     if digit == target:
#         value=True
#         print(value)
#         return
#     number=number//10
#     checker_fn(number,target)
# checker_fn(4286,8)
# checker_fn(4286,1)

# # 8.
# count=0
# def counting_fun(str):
#     global count
#     if str=="":
#         print(count)
#         count=0
#         return
#     str=str[:-1]
#     count+=1
#     counting_fun(str)
# counting_fun("")
# counting_fun("apple")
# counting_fun("cat")

# # 9.
# def vowel_counter(text,count=0):
#     if text=="":
#         print(count)
#         return
#     if text[:-1].lower() in "aeiou":
#         count+=1
#     vowel_counter(text[:-1],count)
# vowel_counter("Apple")

# # 10.
# def pallindrome(str,i=0):
#     if i>=len(str)//2:
#         return True
#     if str[i]!=str[-1-i]:
#         return False
#     return pallindrome(str,i+1)
# print(pallindrome("madam"))