import random
from hangman_words import word_list
from hangman_art import HANGMAN_STAGES,logo



print(logo)
lives = 6
selected_word = random.choice(word_list)
print(selected_word)



placeholder = " "
word_length = len(selected_word )
for i in range(word_length):
    placeholder = placeholder + '_'
print(placeholder)

game_over = False
correct_letters = []
while not game_over:
    print(f"word to guess is : {lives}\n ***********???/6 lives left*************")
    guess =  input("Enter your guess: ").lower()
    if guess in correct_letters:
        print(f"You have already guessed {guess}!")
    display = " "
    for letter in selected_word:
        if letter == guess:
            display = display + letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display = display + letter
        else:
            display = display + "_"
    print(display)

    if guess not in selected_word:
        lives = lives - 1
        print(f"You guessed {guess} that is not in the word.you lose the life")
        if lives == 0:
            game_over = True
            print("************You Lose!***********")




    if "_" not in display:
        game_over = True
        print("**********You win!*********8")

    print(HANGMAN_STAGES[lives])