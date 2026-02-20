#find peak element in an array
def find_peak(arr):
    n=len(arr)
    for i in range(n):
        if (i==0 or arr[i]>=arr[i-1]) and (i==n-1 or arr[i]>=arr[i+1]):
            return arr[i]
arr=[1,3,20,4,1,0]
print(find_peak(arr))
