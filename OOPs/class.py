class employee:
    name="ashish"
    enrollment="007"                    #this is a class attribute
    salary=12000000
    language="python"

ashish=employee()
ashish.name="ashish singh"              #this is a object attribute
print(ashish.name,ashish.salary,ashish.language)

harry=employee()
harry.name="harry roro"
print(harry.name,harry.salary,harry.language)

# here name is object/instance attribute and salary and language are object attributes as they directly belong to the class