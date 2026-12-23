# s = input("Enter a string: ")
# a = "01689"
# result = ""
# for ch in s:
#     if ch in a:
#         if ch == "6":
#             result += "9"
#         elif ch == "9":
#             result += "6"
#         else:
#             result += ch
# result = result[::-1]
# if result == s:
#     print("True")
# else:
#     print("False")

# n = list(map(int, input().split()))
# a = []
# for i in range(len(n)):
#     result = 1
#     for j in range(len(n)):
#         if i!=j:
#             result *= n[j]
#     a.append(result)
# print(a)


# n = list(map(int, input().split()))
# a = []
# i = 0
# while i<len(n) :
#     j = 0
#     result = 1
#     while j<len(n):
#         if i!=j:
#             result *= n[j]
#         j+=1
#     a.append(result)
#     i+=1

# print(a)
    

# s = input()
# d = {}
# for ch in s:
#     d[ch] =d.get(ch,0)+1
# for ch in s:
#     if d[ch]==1:
#         print(ch)
#         break

# def num():
#     x = 20
#     def all():
#         nonlocal x
#         x = 30
#     all()
#     print(x)

# a = {10,20,30}
# z = 30
# print(hash(z))

# def num(n):
#     if n==0:
#         return
#     print(n, end = " ")
#     num(n-1)
# num(10)

# def fact(n):
#     if n == 0 or n ==1:
#         return n
#     return n*fact(n-1)
# print(fact(5))
digit = 0
def reverse(n,ans = 0):
    if n == 0:
        return ans
    global digit
    digit = n%10
    ans = ans*10 + digit
    return  reverse(n//10,ans)
print(reverse(1234))




    