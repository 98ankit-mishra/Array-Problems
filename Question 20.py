#Rotate Array to the left by k positions
def rotate_array_left(arr,k):
    n=len(arr)
    k=k%n
    return arr[k:]+arr[:k]
# Example usage
arr=[1,2,3,4,5]
k=2
rotated=rotate_array_left(arr,k)
print(f"Original array: {arr}")
print(f"Rotated array: {rotated}")
