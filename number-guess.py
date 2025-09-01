import random

print("Welcome to NUMBER GUESS game")

def menu():
    print("1. Start Game")
    print("2. Quit Game")
    print("3. info")
    
menu()

choice = input("Select: ")

if choice == "1":
    
    number = random.randint(0,100)
    
    while True:
    
        guess = int(input("Please enter your guess:"))
    
        if guess > number:
        
            print("Please enter a smaller number.")
    
        elif guess < number:
            print("Please enter a bigger number.")
        
        else:
            print("You won! True Guess :)))")
            break
if choice == "2":
    
    print("See you later!")
        
if choice == "3":
    
    print("This game for fun and my first game")    
    