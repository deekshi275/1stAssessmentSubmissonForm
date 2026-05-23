# s =  "the cat and the dog and the bird"
# s = "apple banana apple cherry banana"
# s = "Hello world hello"
s = "one"

def WordFrequency(s):
    list = s.split()
    h = {}
    for i in list:
        h[i] = h.get(i,0)+1

    first = 0
    val = ''
    for  j in h:
        if h[j] >first:
            if j>val:
                val = j
                first = h[j]
    return val

print(WordFrequency(s))