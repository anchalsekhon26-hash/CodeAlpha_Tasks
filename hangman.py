import random
word_list = ["congratulations","randomly","panda","punch","mango"]
stages = ['''
+--------+
 |        |
 O        |
/|\\      |
/ \\      |
          |
===========
''','''
+--------+
 |       |
 O       |
/|\\     |
/        |
         |
==========
''','''
+--------+
 |       |
 O       |
/|\\     |
         |
         |
==========
''','''
+--------+
 |       |
 O       |
/|       |
         |
         |          
==========
''','''
+--------+
 |       |
 O       |
/        |
         |
         |
==========
''','''
+--------+
 |       |
 O       |
         |
         |
         |
==========
''','''
+--------+
 |       |
         |
         |
         |
         |
'''                   
         ]
lives = 6
chosen_word = random.choice(word_list)
display = []
for i in range(len(chosen_word)):
    display += '_'
print(display)
game_over = False
while not game_over:
    guessed_letter = input("Guess a letter:").lower()
    for position in range (len(chosen_word)):
        letter = chosen_word[position]
        if letter == guessed_letter:
            display[position] = guessed_letter
    print(display)
    if guessed_letter not in chosen_word:
        lives -= 1
        print(f"Wrong guess! You have {lives} lives left")
        if lives == 0:
            game_over = True
            print(f"You lose! The correct word was: {chosen_word}")
        if '_' not in display:
            game_over = True
            print("You Win!!")
        print(stages[lives])


