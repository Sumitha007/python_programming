s = input("Enter a string: ")
a = "01689"
result = ""
for ch in s:
    if ch in a:
        if ch == "6":
            result += "9"
        elif ch == "9":
            result += "6"
        else:
            result += ch
result = result[::-1]
if result == s:
    print("True")
else:
    print("False")
    