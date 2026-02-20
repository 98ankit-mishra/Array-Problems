#Find the intersection of the two arrays.
def find_inttersections(arr1,arr2):
    seen=set()
    result=[]
    for i in arr1:
        seen.add(i)
    for j in arr2:
        if j in seen:
            result.append(j)
    return result
# Example usage
arr1=[1,2,3,4,5]
arr2=[4,5,6,7,8]
intersections=find_inttersections(arr1,arr2)
print(f"The intersection of the two arrays is: {intersections}")