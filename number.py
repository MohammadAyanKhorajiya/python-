# # this program teach us to use random function and their use 


# import random
# r = random.randrange(1,21)
# print(r)
# ---- this code is basis to teach random 




# import random

# secret_number = random.randint(1, 10)
# user_guess = int(input(" select one number between 1 to 10 : "))

# if user_guess == secret_number:
#     print("You are right !!")
# else:
#     print(f"Sorry, secret number is {secret_number} please try again!")





import random
top_range = input("NUMBER ! ")
if top_range.isdigit():
    top_range = int(top_range)

if top_range<= 0:
    print("enter the number grater than zero !")
else:
    print("try next time, good luck!")

random_number = random.randint(0,top_range)
print(random_number)


