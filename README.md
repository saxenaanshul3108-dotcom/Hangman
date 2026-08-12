# Hangman CLI

A simple command-line Hangman game built in Python. Guess letters to reveal a hidden word before you run out of attempts.

## Features

- **Random word selection** — picks a word from a built-in word list each round
- **Letter-by-letter guessing** — reveals correctly guessed letters in place
- **Attempt tracking** — 6 wrong guesses allowed before you lose
- **Duplicate guess detection** — warns you if you guess the same letter twice
- **Win/loss detection** — announces the result and reveals the word if you lose

## Requirements

- Python 3.x (no external libraries needed)

## Usage

```bash
python hangman.py
```

Guess one letter at a time when prompted. The word is fully revealed when you win, or shown to you if you run out of attempts.

## Example

```
_ _ _ _ _ _
Guess a letter: p
p _ _ _ _ _
Guess a letter: y
p y _ _ _ _
Guess a letter: z
Wrong!... Attempts left 5
```

## Word List

Words are hardcoded in the `words` list at the top of the script:

```python
words = ["python", "hangman", "programming", "developer", "keyboard"]
```

Add or edit entries here to customize the game.

## Possible Improvements

- Add ASCII-art gallows that updates with each wrong guess
- Load words from an external file for a larger, easier-to-edit word bank
- Add difficulty levels (word length, category)
- Track score across multiple rounds

## License

Free to use and modify.
