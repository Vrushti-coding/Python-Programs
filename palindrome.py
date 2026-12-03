# What is palindrome number:
# Palindrome number is a number that remains the same when we reverse it.

# num = int(input("Enter a number:"))
# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#     print("Palindrome Number")
# else:
#     print("Not a Palindrome number")  


# Palindrome String
# word = "vraj"
# reverse = word[::-1]

# if word == reverse:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# Palindrome string using for loop
word = "vraj"
reverse = ""
for i in word:
    reverse = i + reverse

print(reverse)