
import random

def play_hangman():
    # 1. 5 predefined words ki list
    words = ["python", "internship", "developer", "coding", "program"]
    secret_word = random.choice(words)
    
    # Trackers
    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6

    print("--- Welcome to Hangman Game! ---")
    
    while incorrect_guesses < max_attempts:
        # Word ka current state display karna (e.g., p _ t h _ _ )
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("\nWord:", " ".join(display_word))
        print(f"Attempts left: {max_attempts - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        # User input
        guess = input("Guess a letter: ").lower().strip()
        
        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try another one!")
            continue
            
        # Letter add karna guessed set me
        guessed_letters.add(guess)
        
        # Check if guess correct hai ya galat
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            print(f"Oops! '{guess}' is not in the word.")
            incorrect_guesses += 1
            
        # Win condition check karna
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\n🎉 Congratulations! You guessed the word: '{secret_word}'!")
            break
    else:
        print(f"\n😢 Game Over! You ran out of attempts. The word was: '{secret_word}'.")

if __name__ == "__main__":
    play_hangman()