
# class A:
#     def pattern7(self, n):
#         for i in range(n):
#             for j in range(i):
#                 print(" ",end="")
#             for j in range(2*n-(2*i+1)):
#                 print("*",end="")
#             for j in range(i):
#                 print(" ",end="")
#             print()

                
            
# obj=A()
# obj.pattern7(4)


# diamond pattern

# class A:
#     def pattern7(self, n):
#         for i in range(n):
#                     for j in range(n-i-1):
#                         print(" ",end="")
#                     for j in range(2*i+1):
#                         print("*",end="")
#                     for j in range(n-i-1):
#                         print(" ",end="")
#                     print()

#         for i in range(n):
#             for j in range(i):
#                 print(" ",end="")
#             for j in range(2*n-(2*i+1)):
#                 print("*",end="")
#             for j in range(i):
#                 print(" ",end="")
#             print()

# obj=A()
# obj.pattern7(4)


# class A:
#     def pattern(self, n):
#         for i in range(1,2*n):
#                     if i<=n:
#                         for j in range(i):
#                             print("*",end="")
#                     else:
#                         for j in range(2*n-i):
#                             print("*",end="") 
                   
#                     print()

# obj=A()
# obj.pattern(5)

# class A:
#     def pattern(self,n):
#         for i in range(n):
#             if i%2==0:
#                 start=1
#             else:
#                 start=0
#             for j in range(i+1):
#                 print(start,end="")
#                 start=1-start
#             print()

# obj=A()
# obj.pattern(5)


# class A:
#     def pattern(self,n):
#         for i in range(1,n):
#             for j in range(1,i+1):
#                 print(j,end="")
#             for j in range(2*(n-1)-2*i):
#                 print(" ",end="")
#             for j in range(i,0,-1):
#                 print(j,end="")
                
#             print()

# obj=A()
# obj.pattern(5)



# class A:
#     def pattern(self,n):
#         for i in range(1,n):
#             ch='A'
#             for j in range(1,i+1):
#                 print(ch,end="")
#                 g=ord(ch)+1
#                 ch=chr(g)
                
        
#             print()

# obj=A()
# obj.pattern(6)


# class A:
#     def pattern(self,n):
#         for i in range(1,n):
#             ch='A'
#             for j in range(1,n-i):
#                 print(" ",end="")
#             for j in range(1,2*i):
#                 print(ch,end="")
#                 if j<i:
#                     g=ord(ch)+1
#                     ch=chr(g)
#                 else:
#                     g=ord(ch)-1
#                     ch=chr(g)
                    

#             for j in range(1,n-i):
#                 print(" ",end="")
            
#             print()

# obj=A()
# obj.pattern(6)



# class A:
#     def pattern(self,n):
        
#         for i in range(1,n):
#             start=69-i+1
#             ch=chr(start)
#             for j in range(1,i+1):
#                 print(ch,end="")
#                 c=ord(ch)+1
#                 ch=chr(c)
                
            
#             print()

# obj=A()
# obj.pattern(6)


# class A:
#     def pattern(self,n):
        
#         for i in range(n):
#             for j in range(n-i):
#                 print("*",end="")
#             for j in range(2*i):
#                 print(" ",end="")
#             for j in range(n-i):
#                 print("*",end="")
#             print()
#         for i in range(1,n+1):
#             for j in range(i):
#                 print("*",end="")
#             for j in range(2*n-i*2):
#                 print(" ",end="")
#             for j in range(i):
#                 print("*",end="")
        

                
#             print()
# obj=A()
# obj.pattern(5)



# class A:
#     def pattern(self,n):
        
#         for i in range(1,n*2+1):

#             if i<=n:

#                 for j in range(i):
#                     print("*",end="")
#                 for j in range(2*n-2*i):
#                     print(" ",end="")
#                 for j in range(i):
#                     print("*",end="")
#             else:
#                 for j in range(2*n-i):
#                     print("*",end="")
#                 for j in range(i-(2*n-i)):
#                     print(" ",end="")
#                 for j in range(2*n-i):
#                     print("*",end="")

            
#             print()

    
                

# obj=A()
# obj.pattern(5)



# square
# class A:
#     def pattern(self,n):
#         for i in range(n):
#             for j in range(n):
#                 if i==0 or j==0 or i==n-1 or j==n-1:
#                     print("*",end="")
#                 else:
#                     print(" ",end="")
#             print()
# obj=A()
# obj.pattern(5)




class A:
    def pattern(self,n):
        for i in range(n):
            for j in range(n):
                if i==0 or j==0 or i==n-1 or j==n-1:
                    print("*",end="")
                else:
                    print(" ",end="")
            print()
obj=A()
obj.pattern(5)