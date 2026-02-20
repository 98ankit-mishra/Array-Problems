# Find the sum of all elements in the array
def sum_array(arr):
    total=0
    for i in arr:
        total=total+i
    return total
arr=[1,2,3,4,5]
print("Sum:", sum_array(arr))