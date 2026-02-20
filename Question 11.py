#Remove given element from an array
def remove_element(arr, element):
    for i in range(len(arr)):
        if arr[i] == element:
            arr.pop(i)
            return arr
# Example usage
arr = [1, 2, 3, 4, 5]
element_to_remove = 3
updated_arr = remove_element(arr, element_to_remove)
print(f"Array after removing {element_to_remove}: {updated_arr}")