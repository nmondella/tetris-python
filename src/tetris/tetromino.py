"""
Tetris Game - Classe Tetromino
"""

import random
from typing import List, Tuple
from .constants import TETROMINO_SHAPES, TETROMINO_COLORS


class Tetromino:
    """Rappresenta un singolo tetromino (pezzo di Tetris)"""
    
    def __init__(self, shape_type: str = None):
        if shape_type is None:
            shape_type = random.choice(list(TETROMINO_SHAPES.keys()))
        
        self.shape_type = shape_type
        self.shapes = TETROMINO_SHAPES[shape_type]
        self.color = TETROMINO_COLORS[shape_type]
        self.rotation = 0
        self.x = 3  # posizione iniziale al centro
        self.y = 0
    
    @property
    def current_shape(self) -> List[str]:
        """Restituisce la forma attuale del tetromino basata sulla rotazione"""
        return self.shapes[self.rotation % len(self.shapes)]
    
    def get_cells(self) -> List[Tuple[int, int]]:
        """Restituisce le coordinate delle celle occupate dal tetromino"""
        cells = []
        shape = self.current_shape
        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell != '.' and cell != ' ':
                    cells.append((self.x + col_idx, self.y + row_idx))
        return cells
    
    def rotate(self):
        """Ruota il tetromino di 90 gradi in senso orario"""
        self.rotation = (self.rotation + 1) % len(self.shapes)
    
    def move(self, dx: int, dy: int):
        """Muove il tetromino di dx, dy"""
        self.x += dx
        self.y += dy
    
    def copy(self):
        """Crea una copia del tetromino"""
        new_tetromino = Tetromino(self.shape_type)
        new_tetromino.rotation = self.rotation
        new_tetromino.x = self.x
        new_tetromino.y = self.y
        return new_tetromino