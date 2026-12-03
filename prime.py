# What is prime number:
# A prime number is a number that is greater than 1 and is divisible only by 1 and itself.

no = 2

if no <= 1:
    print("Number is not prime")
else:
    for i in range(2,no):
        if no % i == 0:
            print("Number is not prime")
            break
    else:
        print("Number is prime")