# import random
# def number_guessing_game():
#     number_to_guess = random.randint(1, 100)
#     attempts = 0
#     print("Welcome to the Number Guessing Game!")
#     print("I'm thinking of a number between 1 and 100.")
#     while True:
#         try:
#             guess = int(input("Make a guess: "))
#             attempts += 1
#             if guess < number_to_guess:
#                 print("Too low. Try again.")
#             elif guess > number_to_guess:
#                 print("Too high. Try again.")
#             else:
#                 print(f"Congratulations! You guessed the number in {attempts} attempts.")
#                 break
#         except ValueError:
#             print("Please enter a valid integer.")
# if __name__=="__main__":
#     number_guessing_game()

import random
def number_guessing_game():
    number=random.randint(1,100)
    attempts=0
    print("welcome to the number guessing game ")
    print("we are thinking between 1 and to 100 :")
    while True:
        try:
            guess=int(input("make a guess : "))
            attempts+=1
            if guess < number :
                print("too low ")
            elif guess > number :
                print("too high ")
            else:
                print(" congratulation you guess the  number in attempts  {}  ")
        except:
            print("please enter a integer : ")
    
if __name__=="__main__":
    number_guessing_game()

        
