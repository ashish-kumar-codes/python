n=int(input("enter a no:"))
for i in range(2,n):
    if(n%i)==0:
        print(n, " number is NOT PRIME")
        break
else:
    print(n,"number is PRIME")