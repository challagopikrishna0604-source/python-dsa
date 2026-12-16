#basic hashing technique
def main():
    r=int(input())
    arr=list(map(int,input().split()))

    hash=[0]*13
    for i in range(r):
        hash[arr[i]]+=1

    search=int(input())
    if search>=0:
        print(hash[search])

main()