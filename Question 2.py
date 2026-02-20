# Find the Maximum & Minimum Element in the Array
def find_max_min(arr):
    max_num=arr[0]
    min_num=arr[0]
    for i in arr:
        if i>max_num:
            max_num=i
        if i <min_num:
            min_num=i
    return max_num, min_num
arr=[3,1,4,1,5,9]
max_num, min_num=find_max_min(arr)
print("Maximum:", max_num)
print("Minimum:", min_num)
