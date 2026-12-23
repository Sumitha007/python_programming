from collections import Counter
# def fib(n):
#     if n == 0 or n == 1:
#         return n
#     else:
#         return fib(n-1)+fib(n-2)
# print(fib(6))

a = [1,2,3,4,1,2,3,4]
freq = Counter(a)
print(freq.most_common(2))
    
    