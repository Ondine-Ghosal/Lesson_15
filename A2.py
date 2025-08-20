def arrayTS(a):
    length = len(a)
    if length == 1:
        return a[0]
    return a[0] + arrayTS(a[1:])

a = [1,2, 3, 4, 7]
print("Array's total sum: ", arrayTS(a))