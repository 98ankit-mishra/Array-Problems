#find Maximum Difference(j>i).
def max_difference(arr):
    maax_diff = float('-inf')
    min_element = arr[0]
    for i in range(1, len(arr)):
        for j in range(len(arr)-1):
            if arr[i] - arr[j] > maax_diff:
                maax_diff = arr[i] - arr[j]
    return maax_diff
# Example usage:
arr = [2, 3, 10, 6, 4, 8, 1]
print(max_difference(arr))