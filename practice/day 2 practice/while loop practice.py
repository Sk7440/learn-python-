# separate each digit of a number  and print it on new line 

# a = int(input("enter your number:"))
# while a>0:
    # print(a % 10)
    # a = a // 10
    
    
    
    # accept number at reverse it 
# a = int(input("enter your number:"))
# rev = 0
# while a>0:
    # rev=rev*10+a % 10
    # a = a // 10
# print(rev)
  
# check the number is palindrome or not   

# a = int(input("enter your number:"))
#copy=a
# rev = 0
# while a>0:
    # rev=rev*10+a % 10
    # a = a // 10
# if rev == copy:
#   print("your number is palindrome")
#   else:
    # print("number is not palindrome ")

# random number guessing game 
import random
number = random.randint(1, 10)
tries=0
while True:
    guess = int(input("guess the number between 1 to 10:"))
    if guess == number:
        tries+=1
        print(f"you guessed it right in {tries} tries")
        break
    elif number < guess:
        tries+=1
        print("your guess is high go lower")
    elif number > guess:
        tries+=1
        print("your guess is low go higher")
    else:
        tries+=1
        print("try again")