def MEA(a):
    length = len(a)

    if length == 1:
        return a[0]
    
    return max(a[0], MEA(a[1:]))

a = [1, 5, 678, 983, 45, 2]

print('The largest element in the given array: ', MEA(a))