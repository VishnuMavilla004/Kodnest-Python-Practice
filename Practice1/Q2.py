# Write a program to check whether a number is prime or not.

# i) It is prime.

num=5

if num<=1:
    print("Number is not prime.")
else:
    for i in range(2,num):
        if num%i == 0:
            print("Number is not prime.")
            break
    else:
        print("Number is prime.")

# ii) It is not prime.

num=4

if num<=1:
    print("Number is not prime.")
else:
    for i in range(2,num):
        if num%i == 0:
            print("Number is not prime.")
            break
    else:
        print("Number is prime.")