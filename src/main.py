from cube import RubiksCube
import random

def get_random_scramble(steps=20):
    moves = ["U", "D", "L", "R", "F", "B"]
    return [random.choice(moves) for _ in range(steps)]

if __name__ == "__main__":
    my_cube = RubiksCube()
    
    print("--- SOLVED STATE ---")
    my_cube.show()
    
    scramble = get_random_scramble(12)
    print(f"\nAPPLYING SCRAMBLE: {' '.join(scramble)}\n")
    
    for m in scramble:
        my_cube.execute_move(m)
        
    print("--- SCRAMBLED STATE ---")
    my_cube.show()