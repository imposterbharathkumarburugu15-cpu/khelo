# simulator/commentary.py
import random

commentators = {
    "Ravi Shastri": {
        "other": ["What a match we have in store today!", "This is going to be an absolute cracker!"],
        "dot": ["What a BALL batsman missed it!", "You beauty - great ball!"],
        "boundary": ["That's gone like a tracer bullet!", "That's out of the ground! Into the stands!"],
        "six": ["That's gone miles... it's a maximum!", "What a hit! That's gone into orbit!"],
        "wicket": ["GONE! That's a huge wicket!", "That's a big breakthrough for the bowling side!"]
    },
    "Brian Lara": {
        "ending": ["What a nail-biting show!", "What a match — brilliant contest!"]
    },
    "Sanjana Gangan": {
        "win": ["What a performance by {} - they've shown great character today"],
        "loss": ["{} will be disappointed with that performance"]
    }
}

def rand_comment(event, *args):
    # pick a personality and a template
    p = random.choice(list(commentators.keys()))
    templates = commentators[p].get(event) or ["Good ball."]
    return f"{p}: {random.choice(templates).format(*args)}"
