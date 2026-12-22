
# WORD DETECTIVE - GAME DATA

# Each tuple contains a word and its hint.

WORD_BANK = {
    "Animals": [
        ("ELEPHANT", "A large animal with a trunk."),
        ("PENGUIN", "A bird that cannot fly."),
        ("GIRAFFE", "An animal with a very long neck."),
        ("DOLPHIN", "A clever sea mammal."),
        ("KANGAROO", "An Australian animal that hops.")
    ],

    "Food": [
        ("PIZZA", "A popular round dish with cheese."),
        ("SANDWICH", "Food between slices of bread."),
        ("PANCAKE", "A flat breakfast food."),
        ("CHOCOLATE", "A sweet treat made from cocoa."),
        ("BURGER", "A patty served inside a bun.")
    ],

    "Science": [
        ("PLANET", "A large object that orbits a star."),
        ("OXYGEN", "A gas humans need to breathe."),
        ("VOLCANO", "An opening in Earth's crust."),
        ("MAGNET", "An object that attracts iron."),
        ("GRAVITY", "The force that pulls objects together.")
    ],

    "Technology": [
        ("KEYBOARD", "A device used to type."),
        ("INTERNET", "A worldwide computer network."),
        ("ROBOT", "A machine that performs tasks."),
        ("SOFTWARE", "Programs used by a computer."),
        ("PYTHON", "A popular programming language.")
    ]
}

MAX_WRONG_GUESSES = 6

POINTS_FOR_CORRECT_LETTER = 10

PENALTY_FOR_WRONG_LETTER = 5

HINT_COST = 10
