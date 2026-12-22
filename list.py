a = {1,2,3,4,5}
b = {2,4,6,8,10}
# print(a|b)
print(a&b)

word = "Programming"
a = { }
for ch in word:
    a[ch] = a.get(ch,0)+1
print(a)

