def f_to_c(f):
    c=5*(f-32)/9
    return c


f=int(input("enter the temp in f: "))
print(f_to_c(f),"°C")


f=int(input("enter the temp in f: "))
n=f_to_c(f)
print(f"{round(n,2)} °C")