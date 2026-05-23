# list =  [3, 1, 4, 1, 5, 9, 2, 6]
# Output= 6

# list = [10, 10, 10]
# Output= -1

# list = [5,3]
# output = 3

def secondlarge(list):
    first = 0
    second = 0

    for i in list:
        if i>first:
            second = first
            first = i
        elif i>second and i!=first:
            second = i
    if second==0:
        return -1
    return second
print(secondlarge(list))