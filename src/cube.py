class RubiksCube:
    def __init__(self):
        
        self.faces = {
            'U': ['W'] * 9, 'D': ['Y'] * 9, 'L': ['O'] * 9,
            'R': ['R'] * 9, 'F': ['G'] * 9, 'B': ['B'] * 9
        }

    def _rotate_layer(self, face_key):
        """Helper to spin the 3x3 stickers on the face itself"""
        f = self.faces[face_key]
        self.faces[face_key] = [f[6], f[3], f[0], f[7], f[4], f[1], f[8], f[5], f[2]]

    
    def move_U(self):
        self._rotate_layer('U')
        temp = self.faces['F'][0:3]
        self.faces['F'][0:3] = self.faces['R'][0:3]
        self.faces['R'][0:3] = self.faces['B'][0:3]
        self.faces['B'][0:3] = self.faces['L'][0:3]
        self.faces['L'][0:3] = temp

    def move_D(self):
        self._rotate_layer('D')
        temp = self.faces['F'][6:9]
        self.faces['F'][6:9] = self.faces['L'][6:9]
        self.faces['L'][6:9] = self.faces['B'][6:9]
        self.faces['B'][6:9] = self.faces['R'][6:9]
        self.faces['R'][6:9] = temp

    def move_R(self):
        self._rotate_layer('R')
      
        u_slice = [self.faces['U'][2], self.faces['U'][5], self.faces['U'][8]]
        self.faces['U'][2], self.faces['U'][5], self.faces['U'][8] = self.faces['F'][2], self.faces['F'][5], self.faces['F'][8]
        self.faces['F'][2], self.faces['F'][5], self.faces['F'][8] = self.faces['D'][2], self.faces['D'][5], self.faces['D'][8]
        self.faces['D'][2], self.faces['D'][5], self.faces['D'][8] = self.faces['B'][6], self.faces['B'][3], self.faces['B'][0]
        self.faces['B'][6], self.faces['B'][3], self.faces['B'][0] = u_slice

    def move_L(self):
        self._rotate_layer('L')
        u_slice = [self.faces['U'][0], self.faces['U'][3], self.faces['U'][6]]
        self.faces['U'][0], self.faces['U'][3], self.faces['U'][6] = self.faces['B'][8], self.faces['B'][5], self.faces['B'][2]
        self.faces['B'][8], self.faces['B'][5], self.faces['B'][2] = self.faces['D'][0], self.faces['D'][3], self.faces['D'][6]
        self.faces['D'][0], self.faces['D'][3], self.faces['D'][6] = self.faces['F'][0], self.faces['F'][3], self.faces['F'][6]
        self.faces['F'][0], self.faces['F'][3], self.faces['F'][6] = u_slice

    def move_F(self):
        self._rotate_layer('F')
        u_row = [self.faces['U'][6], self.faces['U'][7], self.faces['U'][8]]
        self.faces['U'][6], self.faces['U'][7], self.faces['U'][8] = self.faces['L'][8], self.faces['L'][5], self.faces['L'][2]
        self.faces['L'][2], self.faces['L'][5], self.faces['L'][8] = self.faces['D'][0], self.faces['D'][1], self.faces['D'][2]
        self.faces['D'][0], self.faces['D'][1], self.faces['D'][2] = self.faces['R'][6], self.faces['R'][3], self.faces['R'][0]
        self.faces['R'][0], self.faces['R'][3], self.faces['R'][6] = u_row

    def move_B(self):
        self._rotate_layer('B')
        u_row = self.faces['U'][0:3]
        self.faces['U'][0], self.faces['U'][1], self.faces['U'][2] = self.faces['R'][2], self.faces['R'][5], self.faces['R'][8]
        self.faces['R'][2], self.faces['R'][5], self.faces['R'][8] = self.faces['D'][8], self.faces['D'][7], self.faces['D'][6]
        self.faces['D'][8], self.faces['D'][7], self.faces['D'][6] = self.faces['L'][6], self.faces['L'][3], self.faces['L'][0]
        self.faces['L'][6], self.faces['L'][3], self.faces['L'][0] = u_row

    def execute_move(self, move):
        #
        logic = {
            "U": self.move_U, "D": self.move_D, "L": self.move_L,
            "R": self.move_R, "F": self.move_F, "B": self.move_B
        }
        if move in logic:
            logic[move]()

    def show(self):
        """Visualizing the cube as a 2D net"""
        def get_row(f, s): return " ".join(self.faces[f][s:s+3])
        
        # Top
        for i in range(0, 9, 3):
            print("      " + get_row('U', i))
        # Middle row (L, F, R, B)
        for i in range(0, 9, 3):
            print(f"{get_row('L', i)} | {get_row('F', i)} | {get_row('R', i)} | {get_row('B', i)}")
        # Bottom
        for i in range(0, 9, 3):
            print("      " + get_row('D', i))