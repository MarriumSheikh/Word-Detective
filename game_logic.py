
import random

from data import (
    WORD_BANK,
    MAX_WRONG_GUESSES,
    POINTS_FOR_CORRECT_LETTER,
    PENALTY_FOR_WRONG_LETTER,
    HINT_COST
)


# Create initial game

def create_game():

    return {
        "player_name": "",
        "total_score": 0,
        "round_number": 0,
        "category": "",
        "word": "",
        "hint": "",
        "guessed_letters": set(),
        "wrong_letters": set(),
        "attempts_left": MAX_WRONG_GUESSES,
        "round_score": 0,
        "hint_used": False,
        "game_over": False,
        "won": False,
        "message": ""
    }


# Start a new round

def start_round(game, category):

    word_options = WORD_BANK[category]

    word, hint = random.choice(word_options)

    game["category"] = category

    game["word"] = word

    game["hint"] = hint

    game["guessed_letters"] = set()

    game["wrong_letters"] = set()

    game["attempts_left"] = MAX_WRONG_GUESSES

    game["round_score"] = 0

    game["hint_used"] = False

    game["game_over"] = False

    game["won"] = False

    game["round_number"] += 1

    game["message"] = "A new mystery word is ready!"


# Display hidden word

def display_word(game):

    visible_letters = []

    for letter in game["word"]:

        if letter in game["guessed_letters"]:

            visible_letters.append(letter)

        else:

            visible_letters.append("_")

    return " ".join(visible_letters)


# Guess a letter

def guess_letter(game, letter):

    letter = letter.strip().upper()

    if game["game_over"]:

        return "This round is over."

    if len(letter) != 1 or not letter.isalpha():

        return "Enter exactly one letter from A to Z."

    if letter in game["guessed_letters"] or letter in game["wrong_letters"]:

        return "You already tried this letter!"

    if letter in game["word"]:

        game["guessed_letters"].add(letter)

        game["round_score"] += POINTS_FOR_CORRECT_LETTER

        game["message"] = "Excellent! Correct letter."

        # Check whether the word is solved

        if set(game["word"]).issubset(game["guessed_letters"]):

            game["won"] = True

            game["game_over"] = True

            game["total_score"] += game["round_score"]

            game["message"] = "Congratulations! You solved the word."

    else:

        game["wrong_letters"].add(letter)

        game["attempts_left"] -= 1

        game["round_score"] = max(
            0,
            game["round_score"] - PENALTY_FOR_WRONG_LETTER
        )

        game["message"] = "Incorrect letter!"

        if game["attempts_left"] <= 0:

            game["game_over"] = True

            game["won"] = False

            game["total_score"] += game["round_score"]

            game["message"] = "No attempts left. Game over!"

    return game["message"]


# Use hint

def use_hint(game):

    if game["game_over"]:

        return "Round is already over."

    if game["hint_used"]:

        return "You already used your hint."

    game["hint_used"] = True

    game["round_score"] = max(
        0,
        game["round_score"] - HINT_COST
    )

    game["message"] = "Hint: " + game["hint"]

    return game["message"]
