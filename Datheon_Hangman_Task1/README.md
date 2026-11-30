# Datheon Python Internship — Task 1
## Hangman Word Guessing Game (Console)

### Project overview
This is a terminal-based Hangman game written in Python 3. The computer randomly selects a hidden English word. The player guesses one letter at a time and has a maximum of six incorrect attempts.

### Task requirements covered
- Python 3 console application
- Random secret-word selection using `random.choice()`
- English word list stored in `words.txt`
- Six incorrect attempts
- ASCII gallows drawing updates after each incorrect guess
- Previously guessed letters are displayed and tracked in a `set`
- Repeated guesses are rejected without deducting an attempt
- Input validation for one English alphabetic letter
- Clear win and lose messages
- Option to play another round
- Functions used to keep the code modular

### Files
- `hangman.py` — complete game source code
- `words.txt` — English words used by the game
- `README.md` — instructions and explanation
- `run_game.bat` — optional Windows launcher

### Requirements
- Python 3.8 or newer
- No external Python packages are required.

### How to run in VS Code
1. Extract the ZIP file.
2. Open the extracted `Datheon_Hangman_Task1` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:

   ```bash
   python hangman.py
   ```

   On some Windows installations, use:

   ```bash
   py hangman.py
   ```

### How to play
1. The computer selects a secret word.
2. Underscores show the letters that have not yet been guessed.
3. Type one letter and press Enter.
4. Correct guesses reveal the letter.
5. Incorrect guesses add a part to the ASCII Hangman drawing and use one attempt.
6. You win by revealing every letter before reaching six incorrect guesses.
7. At the end, enter `Y` to play again or `N` to exit.

### Code structure
- `load_words()` reads the word list. A small built-in fallback list is used if `words.txt` cannot be read.
- `choose_word()` selects a random word.
- `display_game()` prints the current game state.
- `get_guess()` validates input and prevents duplicate guesses.
- `play_game()` controls one round.
- `main()` controls replay and exit.

### Before submission
Run the game yourself in the terminal and take screenshots showing:
- The game starting
- A correct and an incorrect guess
- The win or game-over screen

Make sure you understand the functions so you can explain the project during your internship review.
