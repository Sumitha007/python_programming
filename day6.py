

from collections import deque
# def fib(n):
#     if n == 0 or n == 1:
#         return n
#     else:
#         return fib(n-1)+fib(n-2)
# print(fib(6))

# a = [1,2,3,4,1,2,3,4]
# freq = Counter(a)
# print(freq.most_common(2))

# freq = Counter("apple")
# print(list(freq.elements()))

# d = defaultdict(list)
# a = defaultdict(str)
# d["fruits"].append("apple")
# d["fruits"].append("banana")
# d["name"]
# print(a)
# print(d)

a = deque([1,2,3,4])
a.appendleft(9)
a.popleft()
print(a)
# a.rotate()
# print(a)