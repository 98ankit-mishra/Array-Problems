#Merge Two Sorted Arrays
def merge_sorted_arrays(arr1, arr2):
    i=0
    j=0
    result=[]
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<arr2[j]:
            result.append(arr1[i])
            i+=1
        else:
            result.append(arr2[j])
            j+=1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
# Example usage

arr1 = [1, 3, 5]
arr2 = [2, 4, 6]
merged = merge_sorted_arrays(arr1, arr2)
print(f"Merged sorted arrays: {merged}")
