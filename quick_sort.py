def Quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]
    for x in arr[1:]:
        if x<=pivot:
            left.append(x)
        else:
            right.append(x)
    return Quick_sort(left)+[pivot]+Quick_sort(right)
arr=[10,3,9,5,1]
print("before sorting:",arr)
print("after sorting:",Quick_sort(arr))