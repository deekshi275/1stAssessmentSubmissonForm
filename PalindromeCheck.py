# s =  "A man a plan a canal Panama"
# s ="racecar"
# s ="Hello"
# s = "No lemon, no melon"
s = " "

def poly(s):
    arr = []
    for i in s:
        if i==' ':
            continue
        else:
            arr.append(i.lower())
    s1 = ''
    reversed = ''
    for i in arr:
        s1+=i
        reversed= i+reversed
    return (s1==reversed)

print(poly(s))