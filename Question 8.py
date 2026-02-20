#Find Pair with given sum in an array
def find_pair_with_sum(arr, target_sum):
    arr.sort()
    left,right=0,len(arr)-1
    while left<right:
        current_sum=arr[left]+arr[right]
        if current_sum==target_sum:
            return (arr[left],arr[right])
        elif current_sum<target_sum:
            left+=1
        else:
            right-=1
    return None
# Example usage
arr = [1, 2, 3, 4, 5]
target_sum = 6
result = find_pair_with_sum(arr, target_sum)
print(f"Pair with sum {target_sum}: {result}")