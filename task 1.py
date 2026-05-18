#1. Largest of three numbers.
a = 5
b = 8
c = 10
if a >=b and a >=c :
    print("a is the greatest")
elif b >=a and b >=c :
    print("b is the greatest")
else :   print("c is the greatest")

#2. Whether a given year is a leap year or not.
year = 2000
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else : 
    print(year, "is not a leap year")

#3. Check if a character is a vowel or consonant.
char = "a"
if char in "aeiouAEIOU" :
    print(char, "is a vowel")
else :
    print (char, "is a consonant")

#4. Check whether a number is divisible by both 5 and 11 or not.
num = 100
if num % 5 == 0 and num % 11 == 0 :
    print(num, "is divisible by both 5 and 11")
else :
    print(num, "is not divisible by both 5 and 11")

#5. Calculate the sum of first N natural numbers using a while loop.
N = int(input("Enter a number : "))
print("Sum of the natural numbers : ")

#6. multiplication table of a given number using a while loop.
n = int(input("Enter a number : "))
a = 1
while a<=10:
    print (n*a)


