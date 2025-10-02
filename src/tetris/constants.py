"""
Tetris Game - Costanti e configurazioni
"""

# Dimensioni della finestra
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 30

# Dimensioni del campo di gioco
PLAY_AREA_WIDTH = GRID_WIDTH * CELL_SIZE
PLAY_AREA_HEIGHT = GRID_HEIGHT * CELL_SIZE
PLAY_AREA_X = (WINDOW_WIDTH - PLAY_AREA_WIDTH) // 2
PLAY_AREA_Y = (WINDOW_HEIGHT - PLAY_AREA_HEIGHT) // 2

# Colori (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)

# Colori dei tetromini
TETROMINO_COLORS = {
    'I': CYAN,
    'O': YELLOW,
    'T': PURPLE,
    'S': GREEN,
    'Z': RED,
    'J': BLUE,
    'L': ORANGE
}

# Forme dei tetromini
TETROMINO_SHAPES = {
    'I': [
        ['....', 'IIII', '....', '....'],
        ['.I..', '.I..', '.I..', '.I..'],
        ['....', 'IIII', '....', '....'],
        ['.I..', '.I..', '.I..', '.I..']
    ],
    'O': [
        ['OO', 'OO']
    ],
    'T': [
        ['.T.', 'TTT', '...'],
        ['.T.', '.TT', '.T.'],
        ['...', 'TTT', '.T.'],
        ['.T.', 'TT.', '.T.']
    ],
    'S': [
        ['.SS', 'SS.', '...'],
        ['.S.', '.SS', '..S'],
        ['.SS', 'SS.', '...'],
        ['S..', '.SS', '..S']
    ],
    'Z': [
        ['ZZ.', '.ZZ', '...'],
        ['..Z', '.ZZ', '.Z.'],
        ['ZZ.', '.ZZ', '...'],
        ['..Z', '.ZZ', '.Z.']
    ],
    'J': [
        ['J..', 'JJJ', '...'],
        ['.JJ', '.J.', '.J.'],
        ['...', 'JJJ', '..J'],
        ['.J.', '.J.', 'JJ.']
    ],
    'L': [
        ['..L', 'LLL', '...'],
        ['.L.', '.L.', '.LL'],
        ['...', 'LLL', 'L..'],
        ['LL.', '.L.', '.L.']
    ]
}

# Velocità di gioco
INITIAL_FALL_SPEED = 500  # milliseconds
FAST_FALL_SPEED = 50
LEVEL_SPEED_INCREASE = 50  # velocità aumenta ogni livello

# Punteggio
POINTS_PER_LINE = {1: 100, 2: 300, 3: 500, 4: 800}
POINTS_PER_LEVEL = 1000

# Frequenza di aggiornamento
FPS = 60