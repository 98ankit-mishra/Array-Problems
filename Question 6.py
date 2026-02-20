#Check if an array is sorted 
def is_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i]<arr[i+1]:
            continue
        else:
            return False
    return True
arr=[1,2,3,6,5]
print("Is sorted:", is_sorted(arr))