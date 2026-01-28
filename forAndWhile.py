#-------------------for loop using questions-------------------
"""
# 1.	Write a program to print numbers from 1 to 100. 
n = 1
for i in range(1,100+n):
    print(i)


# 2.	Write a program to print all even numbers between 1 and 50. 

n = 1
for i in range(1, 50+n):
    if i % 2 == 0:
        print(i)

# 3.	Write a program to print the sum of first n natural numbers. 

num = int(input("Enter the number: "))
sum = 0
for i in range(1, num+1):
 sum = sum+i
print(f"sum of first {num} natural sum is: {sum}")

# 4.	Write a program to print the multiplication table of a given number. 

num = int(input("Enter the number: "))
for i in range(1,11):
    multi = num*i
    print(num, "x", i, "=", multi)

8.	Write a program to print all prime numbers between 1 and 100. 
for num in range(2, 100):
    if num == 2 or num == 3:
       print(num)
    elif num % 2 !=0 and num % 3 != 0:
        print(num) 
        
        

# 9. Write a program to calculate the factorial of a number using a for loop. 

num = int(input("Enter the number: "))
fact = 1
# series = ""
for i in range(1, num+1):
 fact = fact * i
 print(f" {i} of factorial  = {fact}")
 

num = int(input("Enter the number: "))
fact = 1
series = ""
for i in range ( 1, num+1):
  fact = fact * i
  if i == 1:
    series = str(i)
  else:
    series = series + " * " + str(i)
    print(f" {i} = {series} = {fact}")



#-------------------While loop using questions-------------------
# Que11.	Write a program to print numbers from 1 to 50 using a while loop. 

n = 1
while n <= 50:
    print(n)
    n = n + 1

# Que12.	Write a program to print all odd numbers between 1 and 50. 

n = 1
while n <= 20:
 if n % 2 != 0:
    print(n)
 n = n + 1

# 13.Que Write a program to calculate the sum of digits of a number. 

num = int(input("Enter the number: "))
sum = 0
while num > 0:
  digit = num%10
  sum = sum + digit
  num = num // 10
print(f"sum of digits: {sum}")


# Que14. Write a program to reverse a number using a while loop. 

num = int(input("Enter the number: "))
rev = 0
while num > 0:
  digit = num%10
  revs = revs * 10+ digit
  num = num // 10
print(f"reverse of digits: {revs}")

# Que15. Write a program to find the factorial of a number using a while loop. 

num = int(input("Enter the number: "))
fact = 1
while num > 0:
  fact = fact * num
  num = num - 1
print(f"factorial of: {fact}")

# Que16. Write a program to keep taking input from the user until the user enters 0. 

while True:
 num = int(input("Enter a number (0 to stop):"))
 if num == 0:
   break
 print("program stopped because you entered 0")

---------------------OR--------------------

num = int(input("Enter a number (0 to stop): "))

while num != 0:
    print("You entered", num)
    num = int(input("Enter a number (0 to stop): "))

    print("program stopped because you entered 0")


# 17.	Write a program to find the largest digit in a number. 

num = int(input("Enter the number: "))
largest = 0
while num > 0:
    digit = num%10
    # largest = largest + digit
    if digit > largest:
        
        largest = digit
    num = num//10
print(f"largest digit is: {largest}")


# 19.	Write a program to print the Fibonacci series up to n terms. 

num = int(input("Enter how many terms: "))
a =  0
b = 1
count = 0
while count < num:
    print(a,end=" ")
    c = a + b
    a = b
    b = c
    count += 1


# Que20.	Write a program to implement a number guessing game using a while loop. 

secret = 7
guess = int(input("Guess the number: "))
while guess != secret:
     if guess < secret:
         print("Too small!")
     else:
        print("Too big!")
     guess = int(input("Try again: "))
print("Congratulations! You guessed the correct number.")

"""







