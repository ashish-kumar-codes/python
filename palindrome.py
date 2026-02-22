x = int(input("Enter a no. "))
n = str(x)
if n == n[::-1]:
    print("palindrome")
else:
    print("not a palindrome")
