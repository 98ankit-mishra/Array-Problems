#find the first missing positive integer in an array
def first_missing_positive(arr):
    set_arr = set(arr)
    i=1
    while True:
        if i not in set_arr:
            return i
        i += 1
arr = [3, 4, -1, 1]
print(first_missing_positive(arr))
