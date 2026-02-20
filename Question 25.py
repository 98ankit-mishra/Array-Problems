#find majority element in an array
def majority_element(arr):
    count={}
    for i in arr:
        count[i]=count.get(i,0)+1
        if count[i]>len(arr)//2:
            
            return i
    return -1
arr=[2,2,1,1,1,2,2]
print(majority_element(arr))
