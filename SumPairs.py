# arr=[2, 7, 11, 15]
# target=9
# Output: [[2,7]]

# arr=[1, 2, 3, 4, 5]
# target=5
# Output: [[1,4], [2,3]]

# arr=[3, 3, 3]
# target=6
# Output: [[3,3]]

arr=[1, 2, 3]
target=10
# Output :  []


def SumPairs(arr,target):
    list = []
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            if target ==arr[i]+arr[j]:
                list.append([arr[i],arr[j]])
    return (list)

print(SumPairs(arr,target))