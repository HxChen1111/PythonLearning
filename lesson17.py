#while else结构
#Set the secret number as 9.
# The user has up to 3 guesses. After each input, the guess count increases.
# If the number is guessed correctly, print winning message and exit the loop.
# If all chances are used up without a correct guess, print failure message.
secret_number = 9
guess_count = 0
guess_limit = 3
while guess_count < guess_limit:
    guess = int(input("Guess: "))
    guess_count += 1
    if guess == secret_number:
        print('You won!')
        break
else:
    print('Sorry,you failed')
