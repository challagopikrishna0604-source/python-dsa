def main():
    n=int(input())
    arr=list(map(int,input().split()))

    hash_arr=[0]*13
    for i in range(n):
        hash_arr[arr[i]]+=1

    q=int(input())    
    while q>0:
        number=int(input())
        print(hash_arr[number])
        q-= -1
        
main()