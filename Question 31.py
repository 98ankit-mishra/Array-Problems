#find equilibrium index of an array, where the sum of elements on the left is equal to the sum of elements on the right.
def equilibrium_index(arr):
    total_sum = sum(arr)
    left_sum = 0

    for i in range(len(arr)):
        total_sum -= arr[i]

        if left_sum == total_sum:
            return i

        left_sum += arr[i]

    return -1
# Example usage:
arr = [-7, 1, 5, 2, -4, 3, 0]
print(equilibrium_index(arr))