#Maximum sum subarray (Kadane's Algorithm)
def max_subarray_sum(arr):
    max_sum = float('-inf')
    current_sum = 0
    for i in arr:
        current_sum +=i
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
arr = [-2,1,-3,4,-1,2,1,-5,4]
print(max_subarray_sum(arr))