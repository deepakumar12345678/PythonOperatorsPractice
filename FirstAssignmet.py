"""Que1. What is the output of the following code? 

(a < b < 20)
(a<b)and(b<20)
(a<b) = (5<10)= True
(b<20) = (10<20)= True
True and True =True

a = 5 
b = 10 
print(a < b < 20) #True

# Que2. Predict the output:

True = 1
False = 0
(1 + 0 * 1)=1

x = True 
y = False 
print(x + y * x) #1

# Que3.	What does this expression evaluate to? 
If the power of a number is zero the result will always be 1.
Right to Left
(4 ** 0 ** 2)
(0**2)=0
(4**0)=1

print(4 ** 0 ** 2) #1

# Que4.	Find the result of this bitwise operation: 
To compare a binary value we add 0 to the left side.
12 = 1100
5  = 101

  1100
 ^0101
  1001
  1001 = 9

a = 12  
b = 5   
print(a ^ b) #9

# Que5.	Guess the output:
 and operator:
 1 to 1 = 1
 0 to 1 = 0
 1 to 0 = 0
 0 to 0 = 0

 Or Operator:
 1 to 1 = 1
 0 to 1 = 1
 1 to 0 = 1
 0 to 0 = 0

(3 and 0) = 0
(0 and 3) = 0
0 or 0 = 0

print((3 and 0) or (0 and 3)) #0

 
# Que6.	What's the output of this tricky comparison? 

-5 se 256 
These numbers are already stored in cache memory.
same Memory and same object

print(256 is 256) #True

These numbers are not stored in the cache memory.
call karne per new integer object banta hai.
different Memory and different Object
 
print(id(257) is id(257)) #False

# Que7.	Evaluate this expression: 

~a = -(a + 1)
(-(a+1)+1)
(-(7+1)+1)
(-8+1)= -7

a = 7 
print(~a + 1) #-7
 
#Ques 8.	What will this print?
(True or False) = True
(True and False) = False
(Trur and False) = False
(not False) = True

a = True 
b = False 
print((a or b) and not (a and b)) #True


# Que9.	What's the output? 
(10 > 5 == True)
(10 > 5) and (5 == True)
(True and False) = False

print(10 > 5 == True) #False
 
#Que10.	Evaluate this expression:

 ()
 **
 *   /   //   %
 +   -
 <   >   <=   >=   ==   !=
 not
 and
 or
 
 (**, //, *, %, +)

print(2 + 3 * 4 ** 2 // 8 % 3) #2


#Que 11.	What does this expression evaluate to? 

 x<<n = x(2**n)
 x = 1, n = 2+1 = 3
= 1(2**3) = 8
print(1 << 2 + 1) #8


# Que 12.	Predict the output: 
a = 3 
b = 2
a *= b +1 #b = 3, a = 9
print(a) #9
 
#Que 13.	Evaluate this chained comparison: 
(3<5) #True
(5>2) #True
(2==2) #True
(3<5)and(5>2)and(2==2) #True

print(3 < 5 > 2 == 2) # True

# Que14.	Guess the result:
Operator Precedence

  //, * , %, +
print(10 // 3 * 3 + 1 % 3) #10

# Que 15.	What is the result of this? 
# 10 = 1010
# 20 = 10100 

#   01010
#  &10100
#   00000

#   01010
#  ^10100
#   11110

#    00000
#   |11110  
     11110

x = 10
y = 20 
print(x & y | x ^ y) #30

# Que16.	Trick with boolean and bitwise:
 
#  True & False = False
#  True ^ False = True
#  False or True = True

a = True
b = False
print(a & b or a ^ b) #True

# Que17. Evaluate this:
# 8>>1?
# x = 8, n = 1
# x//2**n = 8//(2**1) 
# x = 4
# 4<<2
# x = 4, n = 2
# x(2**n)= 4(2**2)=16

x = 8
print(x >> 1 << 2) #16
 
# Que18.	What does this produce?
# True = 1
# False = 0
# True * False = 0
# not False = True = 1
# (5 + 1*0 + 1)= 6

print(5 + True * False + (not False))#6

# Que 19.	Operator confusion:
# (not 0) = True
# False or 1 = 1
# True * 1 = 1

print((not 0) * (False or 1)) #1


# Que20.	Mix of precedence and associativity: 
# 2 ** 2 = 4
# 4 // 2 = 2
# 3 * 2 = 6
# 6 - 1 = 5
# 4 + 5 = 9
print(4 + 3 * 2 ** 2 // 2 - 1)#9

"""
print(~6)