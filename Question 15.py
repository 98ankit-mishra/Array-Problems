#Find the union of the two arrays.
def find_union(arr1,arr2):
    seen=set()
    result=[]
    for i in arr1:
        if i not in seen:
            seen.add(i)
            result.append(i)
    for j in arr2:
        if j not in seen:
            seen.add(j)
            result.append(j)
    return result
# Example usage
arr1=[1,2,3,4,5]
arr2=[4,5,6,7,8]
union=find_union(arr1,arr2)
print(f"The union of the two arrays is: {union}")