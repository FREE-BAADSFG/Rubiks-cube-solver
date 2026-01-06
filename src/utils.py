import random

VALID_MOVES = ["U", "D", "L", "R", "F", "B"]

def generate_scramble(length=20):
 
    scramble = []
    for _ in range(length):
        scramble.append(random.choice(VALID_MOVES))
    return scramble

def parse_scramble_string(scramble_str):
    
    return scramble_str.split()