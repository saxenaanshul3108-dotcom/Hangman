import random

words=["python","hangman","programming","developer","keyboard"]

def hangman():
    word=random.choice(words)
    guessed_letters=[]
    attempts_left=6

    while attempts_left>0:
        display=[letter if letter in guessed_letters else "_" for letter in word]
        print(" ".join(display))

        if "_" not in display:
            print("You won")
            break

        guess=input("Guess a letter: ").lower()
        if guess in guessed_letters:
            print('Already guessed that letter...')
            continue
        guessed_letters.append(guess)

        if guess not in word:
            attempts_left-=1
            print(f"Wrong!... Attempts left {attempts_left}")
        if attempts_left==0:
            print(f"You lost!... The word was : {word}")
            break
hangman()
