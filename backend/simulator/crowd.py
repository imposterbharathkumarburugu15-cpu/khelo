# simulator/crowd.py
import random

crowd_cheers = [
    "WHOA! The crowd erupts!",
    "The stadium is on fire!",
    "YESSSS! That's what they came to see!"
]
crowd_groans = [
    "Oh no! Silence in the stands...",
    "The crowd can't believe it!"
]

def random_cheer():
    return random.choice(crowd_cheers)

def random_groan():
    return random.choice(crowd_groans)
