# n = 5
# for i in range(1,5):
#     if i==3:
#         pass
#     print(i)

# a = "Hello"
# b = "lloHe"
# c = a+a
# result = b in c
# print(result)

# a = "Hello"
# vowels = "aeiouAEIOU"
# vowel_count = 0
# consonant_count = 0
# for char in a:
#     if char in vowels:
#         vowel_count +=1
#     else:
#         consonant_count +=1

# print("Vowels:", vowel_count)
# print("Consonants:", consonant_count)

# n = int(input())
# initial = n
# total = 0
# length = len(str(n))
# while n>0:
#     digit = n%10
#     total += pow(digit,length)
#     n = n//10
# if total==initial:
#     print("True")
# else:
#     print("False")

n = int(input())
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c




