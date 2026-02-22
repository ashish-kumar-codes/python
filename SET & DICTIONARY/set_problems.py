# create dict of english words with value as their hindi
words={
    "clever"  : "chalak",
    "success" : "safalta",
    "honesty" : "imaandari",
    "courage" : "sahas",
    "discipline": "anushasan"
    }
w=input("enter the word you want meaning of:")
print(words[w])

# input 8 digit from user and display all unique no. once
s=set()
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
n=input("enter a number:")
s.add(int(n))
print(s)

# can we have 18 and "18" in set
s=set()
s.add(18)
s.add("18")
print(s) 

# check length
s=set()
s.add(20)
s.add(20.0)
s.add('20')
print(len(s))

#Friends name and language
dict={}
name=input("enter friends name:")
lang=input("enter language name:")
dict.update({name:lang})
name=input("enter friends name:")
lang=input("enter language name:")
dict.update({name:lang})
name=input("enter friends name:")
lang=input("enter language name:")
dict.update({name:lang})
name=input("enter friends name:")
lang=input("enter language name:")
dict.update({name:lang})
print(dict)

 