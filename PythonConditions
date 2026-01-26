""" 
-----------------------(Section A) if Conditions-------------------------

Que1. Write a Python program to check if a number is positive. 

num = int(input("Enter a number: "))

if num>0:
    print("number is Positive.")

# Que2.	Print "Eligible to vote" if age is 18 or above. 

num = int(input("Enter a age: "))
if num>=18:
    print("Are you Eligible for Vote.")

#Que3.Check if a number is divisible by 7. 

num = int(input("Enter a Number: "))
if num%7==0:
    print("Number is divisible by 7.")


# Ques4.Print "Pass" if marks are greater than 40. 

num = int(input("Enter the marks: "))
if num > 40:
   print("Student is a pass. ")

# Que5.	Check if a number is greater than 100. 

num = int(input("Enter a Number: "))
if num > 100:
   print("Number is greater than 100. ")


# Que6.	Display a message if temperature exceeds 45°C. 

temp = float(input("Enter a temperature: "))
if temp>45:
    print("Temperature is high.")

    
# Que7.	Check if a string length is more than 8 characters. 

string = input("Enter the string: ")
if len(string)>8:
   print("string is greater than 8 characters.")


# Que8.	Print "Logged In" if password matches "admin123". 

password = input("Enter the password: ")
if password == "admin123":
    print("Logged In success.")

      
# Que9.	Check if a number is a multiple of 10. 

num = int(input("Enter the number: "))
if num % 10 == 0:
    print("Number is a multiple of 10")

  
# Que10. Print a warning if balance is below minimum limit. 

balance = int(input("Enter the balance: "))
if balance < 100:
    print("Warning balance is low.")

"""
"""
--------------------(Section B) if_else Conditions------------------------

# Que11. Check whether a number is even or odd. 

num = int(input("Enter the number: "))
if num % 2 == 0:
    print("Number is Even.")
else:
    print("Number is Odd.")

# Que12. Find the largest of two numbers. 

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
if num1 > num2:
    print(f"largest number is {num1}")
else:
    print(f"largest number is {num2}")

    
# Que13.	Check whether a person is eligible for driving license. 

age = int(input("Enter the age: "))
if age >= 18:
    print("person is eligible for driving license.")
else:
    print("person is not eligible for driving license.")

# Que14. Print "Pass" or "Fail" based on marks. 

marks = int(input("Enter the marks: "))
if marks >= 33:
    print("student is pass.")
else:
    print("student is Fail.")


# Que15. Check whether a number is positive or negative.

num = int(input("Enter the number: ")) 
if num > 0:
    print(f"Number is positive {num}.")
else:
    print(f"Number is negative {num}.")


# Que16.Check whether a character is a vowel or consonant. 

char = input("Enter the Characters: ").lower()
if  char in "aeiou":
    print(f"{char} is Vowel.")
else:
    print(f"{char} is consonant.")

# Que17.	Check if a year is leap or not. 

year = int(input("Enter the year: "))
if (year % 4 == 0 and year % 100 !=0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

# Que18.	Print "Valid Password" or "Invalid Password". 

pas = input("Enter the Password: ")
if pas=="admin@3423":
    print("valid password.")
else:
    print("valid invalid.")


# Que19.	Determine whether salary is taxable or not. 

salary = int(input("Enter the salary: "))
if salary >= 12000:
    print("salary is  taxable.")
else:
    print("salary is not taxable.")


# Que20.	Check whether a number is greater than 50 or not. 
num = int(input("Enter the number: "))
if num > 50:
    print(f"{num} is greater than.")
else:
    print(f"{num} is not greater than.")

"""

# ---------------------- (Section C NESTED IF–ELSE )-------------------------

"""
# Que21.	Find the largest of three numbers. 

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))
if num1 >= num2:
   if num1 >= num3:
       print(f"largest number is {num1}.")
   else:
    print(f"largest number is {num3}.")
else:
 if num2 >= num3:
   print(f"largest number is {num2}.")
 else:
    print(f"largest number is {num3}.")
        
# Que22.	Check whether a number is positive, negative, or zero

num = int(input("Enter the number: "))
if num > 0:
    print(f"{num} is positve.")
else:
    if num < 0:
      print(f"{num} is negative.")
    else:
     print(f"{num} is zero.")


#  Que23.	Assign grades: 
●	A → marks ≥ 90 
●	B → marks ≥ 75 
●	C → marks ≥ 60 
●	Fail → below 60 

marks = int(input("Enter the marks: "))
if marks >= 90:
    print("Grade A.")
else:
    if marks >= 75:
        print("Grade B.")
    else:
        if marks >= 60:
            print("Grade C.")
        else:
            print("Fail")


# Que24.	Check whether a triangle is equilateral, isosceles, or scalene. 

tr1 = int(input("Enter the first side triangle: "))
tr2 = int(input("Enter the second side triangle: "))
tr3 = int(input("Enter the thirs side triangle: "))

if tr1 == tr2:
   if tr2 == tr3:
    print("equilateral triangle.")
   else:
    print("isosceles triangle.")
else:
    if tr1 == tr3:
      print("isosceles Triangle.")
    else:
     if tr2 == tr3:
        print("isosceles Triangle.")
     else:
       print("scalene triangle.")

       
#  Que25.	Check whether a character is uppercase, lowercase, digit, or special character. 

ch = input("Enter the character: ")
if 'A' <= ch <= 'Z':
    print("Uppercase character.")
else:
    if 'a' <= ch <= 'z':
        print("Lowercase character.")
    else:
        if '0'<= ch <= '9':
            print("Digit.")
        else:
            print("Symbol character.")

Que#26.	Calculate electricity bill using slab-wise rates. 

units = int(input("Enter electricity units:"))
if units <= 100:
    bill = units * 2
else:
    if units <= 200:
        bill = (100 * 2) + ((units - 100) * 3)
    else:
        bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)
print(f"Total Electricity bill = ₹{bill}.")


Que#27.	Validate login using username and password. 

user_name = input("Enter the username: ")
pas = input("Enter the password: ")
if user_name == "admin123@gmail.com":
    if pas == "admin123":
     print("login successful.")
    else:
     print("invalide Password.")
else:
    print("invalide username.")


# 28.	Check student result using marks of 3 subjects. 

sub1 = int(input("Enter marks of subject1: "))
sub2 = int(input("Enter marks of subject2: "))
sub3 = int(input("Enter marks of subject3: "))
if sub1 >= 33:
    if sub2 >= 33:
        if sub3 >= 33:
            print("Student is Pass.")
        else:
            print("Student is Fail.")
    else:
         print("Student is Fail.")
else:
    print("Student is Fail.")


# Que29.Find the second largest number among three numbers. 

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))
if (num1 > num2 and num1 < num3) or (num1 < num2 and num1 > num3):
 print(f"Second largest number is {num1}.")
else:
     if (num2 > num1 and num2 < num3) or (num2 < num1 and num2 > num3):
      print(f"Second largest number is {num2}.")
     else:
      print(f"Second largest number is {num3}.")
  
# Que30. Check loan eligibility using age, salary, and credit score. 

age = int(input("Enter the age: "))
salary = int(input("Enter the salary: "))
credit_score = int(input("Enter the credit score: "))
if age >= 20:
    if salary >= 20000:
        if credit_score >= 700:
           print("Loan Approved.")
        else:
            print("Loan is reject (low credit score).")
    else:
         print("Loan is reject (Low salary).")
else:
     print("Loan is reject (Age below 20).")

     """
     
        












        
        




