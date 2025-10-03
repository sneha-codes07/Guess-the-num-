from random import randint 
EASY = 10
HARD = 5
def check_answer(user_guess, actual_answer, turns):
    if user_guess > actual_answer : 
        print("Too high.")
        return turns - 1
    elif user_guess < actual_answer :
        print("Too low.")
        return turns - 1
    else:
        print(f"You got it! The answer is {actual_answer}")
    
def set_difficulty():
    level = input("Choose a difficulty level. Type 'easy' or 'hard': ")
    if level == "easy" :
        return EASY
    else :
        return HARD
        
def game():
    print("""   ___|  |   |  ____|   ___|   ___|      __ __|  |   |  ____|       \  |  |   |   \  |  __ )   ____|   _ \  
  |      |   |  __|   \___ \ \___ \         |    |   |  __|          \ |  |   |  |\/ |  __ \   __|    |   | 
  |   |  |   |  |           |      |        |    ___ |  |          |\  |  |   |  |   |  |   |  |      __ <  
 \____| \___/  _____| _____/ _____/        _|   _|  _| _____|     _| \_| \___/  _|  _| ____/  _____| _| \_\ 
                                                                                                            """)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    answer = randint(1,100)
    print(answer)
    turns = set_difficulty()

    guess = 0
    while guess != answer :
        print(f"You have {turns} attempts remaining to guess the number.")
        guess = int(input("Make a guess : "))
        turns = check_answer(guess, answer, turns)
        if guess == answer:
            return
        if turns == 0 :
            print("You have run out of guesses, you lose.")
            return
        else:
            print("Guess again.")


game()


