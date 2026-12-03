# Number Guessing Game

A simple console game written in Python. The computer picks a random number between 1 and 100, and you try to guess it in a limited number of attempts. After each guess you get a hint: too high or too low.

## Features

- Two difficulty levels: **easy** (10 attempts) and **hard** (5 attempts)
- Hints after every wrong guess
- Input validation (no crashes on wrong input)
- Option to play again

## How to run

You need Python 3.8 or newer. No extra libraries are required.

```bash
git clone https://github.com/N-Matkovskiy/guess-the-number.git
cd guess-the-number
python main.py
```

## Example

```
=============================
   NUMBER GUESSING GAME
=============================
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
Choose a difficulty. Type 'easy' or 'hard': easy

You have 10 attempts remaining.
Guess the number: 50
It's too high.

You have 9 attempts remaining.
Guess the number: 25
You guessed it! The number was 25. YOU WIN!
```

## What I practiced

- `random` module
- Functions and docstrings
- `while` loops and conditions
- Input validation with `try` / `except`
- Constants instead of "magic numbers"

## Author

[N-Matkovskiy](https://github.com/N-Matkovskiy)
