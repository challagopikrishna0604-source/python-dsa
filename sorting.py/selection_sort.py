# selection sorting ....

arr=[23,45,6,7,56,13,4]
for i in range (len(arr)-1):
    min=arr[i]
    for j in range(i+1,len(arr)):
        if arr[j]<min:
            arr[i],arr[j]=arr[j],arr[i]
    print(arr)


updated git hub
again updatd
        
