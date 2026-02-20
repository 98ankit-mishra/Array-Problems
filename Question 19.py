#Find subarrays with a given sum.
def find_subarrays_with_sum(arr, target_sum):
    i=0
    n=len(arr)
    j=n-1
    
    while i<j:
        current_sum=arr[i]+arr[j]
        if current_sum==target_sum:
            return (arr[i], arr[j])
        elif current_sum<target_sum:
            i+=1
        else:
            j-=1
    return None
# Example usage
arr=[1,2,3,4,5]
target_sum=5
result=find_subarrays_with_sum(arr, target_sum)
print(f"Subarray with sum {target_sum}: {result}")