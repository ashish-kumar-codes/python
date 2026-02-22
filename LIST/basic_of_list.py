# python lists are container to store a set of values of any data type 
friends = ["apple", "orange", "5", "5.2", "false", "rohan"]

numbers=[]
string=[]


for item in friends:
    # Check if integer
    if item.isdigit():
        numbers.append(int(item))
    # Check if float
    elif item.replace('.', '', 1).isdigit():
        numbers.append(float(item))
    else:
        string.append(item)
print("Numbers:", numbers)
print("Strings:", string)


print(friends[0])
friends[0] = "pineapple"                #  unlike string list are mutable

print(friends[0]) 
print(friends)
print(friends[2:4])

