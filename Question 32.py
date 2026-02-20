#find maximum product pairs in an array.
def max_product_pairs(arr):
    if len(arr) < 2:
        return None

    arr.sort()
    max_product = max(arr[0] * arr[1], arr[-1] * arr[-2])
    return max_product
# Example usage:
arr = [-10, -20, 5, 2, 3]
print(max_product_pairs(arr))