#Move zero to end of array
def move_zero_to_end(arr):
    j=0
    for i in range(len(arr)):
        if arr[i]!=0:
            arr[j],arr[i]=arr[i],arr[j]
            j+=1
# Example usage
arr=[0,1,0,3,12]
move_zero_to_end(arr)
print(f"Array after moving zeros to the end: {arr}")
