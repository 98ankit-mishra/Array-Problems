# Count frequency of each element in the array
def count_frequency(arr):
    freq={}
    for i in arr:
        if i in freq:
            freq[i]+=1
        else:
            freq[i]=1
    return freq
    
arr=[3,1,4,1,5,9]
print("frequency:", count_frequency(arr))