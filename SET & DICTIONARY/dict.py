marks={
    "ashish":100,
    "harry":99,
    "rohan":55,
    0:"prince"
}

print(marks["ashish"])
print(marks[0])
print(marks.items())             #for all items 
print(marks.keys())              #for only keys
print(marks.values())            #for all values

marks.update({"harry":98})       #update the dict
print(marks)
marks.update({"piyush":91})      #update list by adding 
print(marks)

print(marks.get("shubham"))         #PRINTS NONE
# print(marks["shubham"])             #RETURNS AN ERROR