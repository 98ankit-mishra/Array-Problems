#Remove Duplicates from a Sorted Array
def remove_duplicates(arr):
    seen=set()
    result=[]
    for i in arr:
        if i not in seen:
            seen.add(i)
            result.append(i)
    return result
# Example usage
arr = [1, 1, 2, 3, 3, 4]
unique_arr = remove_duplicates(arr)
print(f"Array with duplicates removed: {unique_arr}")