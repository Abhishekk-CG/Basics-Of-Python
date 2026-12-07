# # 1.
# sum=0
# digit=0
# def even_dig_sum(n):
#     global sum
#     global digit
    
# # 2.
# reverse=0
# num=0
# def rev_num(n):
#     global reverse
#     global num
#     if n<=0:
#         print(reverse)
#         return
#     reverse=(reverse*10)+n%10
#     num=n//10
#     rev_num(num)
# rev_num(5432)

# # 3.      
# def pallindrome(str,i=0):
#     if i>=len(str):
#         return True
#     if str[i]!=str[-1-i]:
#         return False
#     return pallindrome(str,i+1)
# print(pallindrome("level"))

# # 4.
# def counter_fn(str,target,count=0):
#     if str=="":
#         print(count)
#         return
#     if str[-1] in target:
#         count+=1
#     counter_fn(str[:-1],target,count)
# counter_fn("Appalea","a")

# # 5.
# def gcd(n1,n2,greater=None):
#     if greater is None:
#         greater=min(n1,n2)
#     if n1%greater==0 and n2%greater==0:
#         print(greater)
#         return
#     return gcd(n1,n2,greater-1)
# gcd(18,48)

# # 6.
# def is_prime(num,divisor=2):
#     if divisor==num:
#         print(True)
#         return
#     if num%divisor==0:
#         print(False)
#         return
#     is_prime(num,divisor+1)
# is_prime(29)
# is_prime(15)

# # 7.
# def occurence_remover(word,target,result=""):
#     if word=="":
#         return result
#     if word[0]!=target:
#         result+=word[0]
#     word=word[1:]
#     return occurence_remover(word,target,result)
# print(occurence_remover("banana","a"))

# 8.
def to_binary(num,result=""):
    if num==0 and result=="":
        return "0"
    if n==1:
        return "1"
    remainder=n%2

# 9.
def num_present(str):
    if
