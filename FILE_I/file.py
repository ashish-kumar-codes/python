f=open("poem.txt")
c=f.read()
if("twinkle" in c):
    print("twinkle is present in the content")
else:
    print("not present in content")
f.close()