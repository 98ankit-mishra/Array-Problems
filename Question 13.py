#Find the duplicate number in an array.
def find_duplicate(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return num
        seen.add(num)
    return None

# Example usage
arr = [1, 2, 3, 4, 2]
duplicate = find_duplicate(arr)
print(f"The duplicate number is: {duplicate}")