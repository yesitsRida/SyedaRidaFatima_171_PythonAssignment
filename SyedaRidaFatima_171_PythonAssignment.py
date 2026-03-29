# ==============================================
# Name : Syeda Rida Fatima
# Roll No : 171
# Class : BSCS - Section A
# Assignment : Python Practice Assignment
# ==============================================     

# ================  Section #1 =================

# --- Q1: Numbers divisible by 7 and multiple of 5 ---

print(f"Range: {1500} to {2700}")

# Numbers divisible by both 7 and 5
both_conditions = []
for num in range(1500, 2700 + 1):
    if num % 7 == 0 and num % 5 == 0:
        both_conditions.append(num)

print(f"Numbers divisible by both 7 and 5: {both_conditions}")

# I used f which means "f-string" (formatted string literal).
#It lets you insert variables directly into the string using {}.
#Without f, you'd need print("Range: " + str(1500) + " to " + str(2700))

# --- Q2: Factorial without the function, on ly using for loop ---


n = int(input("Enter a number to find its factorial: "))
if n < 0:
    print("Factorial not defined for negative numbers")

factorial = 1
for i in range(1, n + 1):
    factorial *= i  

print(f'Factorial of {n} is : {factorial}')


# --- Q3: Printing from lists along with type ---
list = [1452, 11.23, 1+2j, True, 'w3resource', (0, -1), [5, 12], {"class": 'V', "section": 'A'}]
for item in list:
    # using for loop and also the type function 
    print("Type of", item, "is", type(item)) 

# --- Q4:Even Numbers  ---
s = 100
e = 400

for i in range(s, e + 1):
    if i % 2 == 0:
        print(i)

#------ Q5: Take 1 input and tell divisors --------num= int(input("Enter a number: "))
divisors = []
for i in range(1, num + 1):
    if num % i == 0:
        divisors.append(i)
print(f"Divisors of {num}: {divisors}")



# --- Q6:: Takes 2 inputs and tell the divisors ---

num = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
divisors = []
for i in range(1, num2 + 1):  
    if num % i == 0:
        divisors.append(i)
print(f"Divisors of {num} up to {num2}: {divisors}")


#======= Q7: HCF =======
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
hcf = 1

for i in range(1, min(num1, num2) + 1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i

print("HCF is:", hcf)





#=============== Section#2 ====================


#======== Q1: Area of Rectangle Function =============

def area(length, width):
    return length * width
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(area(x, y))


#========== Q2: Even & Odd Function ============

def check(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
x = int(input("Enter number: "))
print(check(x))

#========== Q3: Reverse String ============
def string(text):
  rev = ""
  for char in text:
    rev = char + rev
  return rev

x = input("Enter string: ")

print(string(x))

#============ Q4: Sum of Digits ==============

def sum(num):
    total = 0
    for char in str(num):
        total = total + int(char)
    return total
x = int(input("Enter number: "))

print("Sum of digits:", sum(x))

#========= Q5: Prime Number =========
def prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

x = int(input("Enter number: "))
print(prime(x))



#======= Q6: Fibonacci Series ===========
def fibonacci(n):
    x = 0
    y = 1

    for i in range(n):
        print(x, end=" ")
        z = x + y
        x = y
        y = z

w = int(input("Enter n: "))

fibonacci(w)


#=======Q7: Vowels Count ============
def vowels(text):
    count = 0
    for char in text:
        if char in "aeiouAEIOU":
            count = count + 1
    return count

x = input("Enter string: ")

print("Vowels:", vowels(x))

#==========Q8: Power Questionn =======
def power(base, exponent):
    result = 1
    for i in range(exponent):
        result = result * base
    return result

x = int(input("Enter base: "))
y = int(input("Enter exponent: "))

print("Result:", power(x, y))    