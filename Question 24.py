#Rearrange Array Alternately:
def rearrange_array(arr):
    arr.sort()
    n=len(arr)
    i=0
    j=n-1
    result=[]
    while i<=j:
        if i!=j:
            result.append(arr[j])
            result.append(arr[i])
        else:
            result.append(arr[i])
        i+=1
        j-=1
    return result
arr=[1,2,3,4,5,6]
print(rearrange_array(arr))
