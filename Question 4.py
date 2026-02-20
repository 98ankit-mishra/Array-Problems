#Find the second largest element in the array
def second_largest(arr):
    if len(arr)<2:
        return None
    largest=float('-inf')
    second_largest=float('-inf')
    for i in arr:
        if i>largest:
            second_largest=largest
            largest=i
        elif i>second_largest and i!=largest:
            second_largest=i
    return second_largest
arr=[3,1,4,1,5,9]
print("Second Largest:", second_largest(arr))
