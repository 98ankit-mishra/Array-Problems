#Check if two arrays are equal:
def are_arrays_equal(arr1,arr2):
    if len(arr1)!=len(arr2):
        return False
    for i in range(len(arr1)):
        if arr1[i]!=arr2[i]:
            return False
        return True
# Example usage
arr1=[1,2,3,4,5]
arr2=[1,2,3,4,5]
arr3=[5,4,3,2,1]
print(f"Are arr1 and arr2 equal? {are_arrays_equal(arr1,arr2)}")
print(f"Are arr1 and arr3 equal? {are_arrays_equal(arr1,arr3)}")