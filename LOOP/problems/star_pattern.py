n=int(input("enter the number"))
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))


n=int(input("enter the number: "))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n)
    else:
        print("*"+" "*(n-2)+"*")
