import random
import time

# Dictionary lists
words = ['apple', 'banana', 'cherry', 'date', 'elder', 'fig', 'grape']
phrases = ['hello world', 'good day', 'nice weather', 'happy birthday', 'see you']

def generate_word():
    return random.choice(words)

def generate_phrase():
    return random.choice(phrases)

def display_hidden(answer, guessed_letters):
    hidden = []
    for char in answer:
        if char.isalpha() and char.lower() in guessed_letters:
            hidden.append(char)
        elif char == ' ':
            hidden.append(' ')
        else:
            hidden.append('_')
    return ' '.join(hidden)

def reveal_letters(answer, hidden, guess, guessed_letters):
    guess = guess.lower()
    guessed_letters.add(guess)
    if guess in answer.lower():
        return display_hidden(answer, guessed_letters)
    return hidden

def is_wrong_guess(answer, guess):
    return guess.lower() not in answer.lower()

def play_game():
    level = input("Choose level: basic or intermediate: ").strip().lower()
    if level == 'basic':
        answer = generate_word()
    else:
        answer = generate_phrase()
    
    guessed_letters = set()
    hidden = display_hidden(answer, guessed_letters)
    lives = 6
    
    print("Welcome to Hangman!")
    print(hidden)
    print(f"Lives: {lives}")
    
    while '_' in hidden and lives > 0:
        start_time = time.time()
        guess = input("Guess a letter: ").strip().lower()
        end_time = time.time()
        
        if end_time - start_time > 15:
            lives -= 1
            print("Time up! Life deducted.")
            print(f"Lives: {lives}")
            continue
        
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid guess. Try a single letter.")
            continue
        
        if guess in guessed_letters:
            print("Already guessed.")
            continue
        
        if is_wrong_guess(answer, guess):
            lives -= 1
            print("Wrong guess. Life deducted.")
            print(f"Lives: {lives}")
        else:
            hidden = reveal_letters(answer, hidden, guess, guessed_letters)
            print(hidden)
        
        if lives == 0:
            print(f"Game over. Answer was: {answer}")
    
    if '_' not in hidden:
        print("You win!")
    
    again = input("Play again? (y/n): ").strip().lower()
    if again == 'y':
        play_game()

# Run the game
if __name__ == "__main__":
    play_game()