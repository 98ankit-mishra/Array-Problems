#Find the leader elements in an array.
def find_leader(arr):
    leader=arr[1]
    for i in range(1,len(arr)):
        if arr[i]>leader:
            leader=arr[i]
    return leader
# Example usage
arr=[16,17,4,3,5,2]
leader=find_leader(arr)
print(f"The leader elements in the array are: {leader}")
