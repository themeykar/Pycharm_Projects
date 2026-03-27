import random

secret_number = random.randint(1, 10)

continue_playing = True

while continue_playing:
    guess = int(input("guess the number: "))
    match guess:
        case int():
            if guess == secret_number:
                print("Congratulations you guessed it!")

            elif guess > secret_number:
                print("oops, your guess is a bit high")

            elif guess < secret_number:
                print("nope!, your guess is too low")

            play = input("do you want to play again?: y/n: ")
            if play == "y":
                continue_playing = True

            else:
                continue_playing = False
