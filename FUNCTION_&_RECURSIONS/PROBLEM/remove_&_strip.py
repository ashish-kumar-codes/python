def rem(l, word):
    result = []
    for item in l:
        if item == word:
            continue          
        result.append(item.replace(word, ""))  
    return result

l = ["rohan", "ashish", "sohan", "mohan", "an"]
print(rem(l, "an"))

