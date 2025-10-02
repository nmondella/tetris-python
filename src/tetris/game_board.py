"""
Tetris Game - Classe Game Board
"""

from typing import List, Tuple, Optional
from .constants import GRID_WIDTH, GRID_HEIGHT, TETROMINO_COLORS
from .tetromino import Tetromino


class GameBoard:
    """Gestisce la griglia di gioco e la logica di posizionamento dei pezzi"""
    
    def __init__(self):
        self.grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.lines_cleared = 0
    
    def is_valid_position(self, tetromino: Tetromino) -> bool:
        """Verifica se il tetromino può essere posizionato nella posizione attuale"""
        cells = tetromino.get_cells()
        
        for x, y in cells:
            # Controllo limiti della griglia
            if x < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT:
                return False
            
            # Controllo collisione con pezzi già posizionati
            if y >= 0 and self.grid[y][x] is not None:
                return False
        
        return True
    
    def place_tetromino(self, tetromino: Tetromino):
        """Posiziona il tetromino sulla griglia"""
        cells = tetromino.get_cells()
        
        for x, y in cells:
            if y >= 0:  # Solo se la cella è visibile
                self.grid[y][x] = tetromino.color
    
    def clear_lines(self) -> int:
        """Rimuove le linee complete e restituisce il numero di linee eliminate"""
        lines_to_clear = []
        
        # Trova le linee complete
        for y in range(GRID_HEIGHT):
            if all(cell is not None for cell in self.grid[y]):
                lines_to_clear.append(y)
        
        # Rimuovi le linee complete
        for y in sorted(lines_to_clear, reverse=True):
            del self.grid[y]
            self.grid.insert(0, [None for _ in range(GRID_WIDTH)])
        
        lines_cleared = len(lines_to_clear)
        self.lines_cleared += lines_cleared
        return lines_cleared
    
    def is_game_over(self) -> bool:
        """Verifica se il gioco è finito (pezzi hanno raggiunto la cima)"""
        return any(cell is not None for cell in self.grid[0])
    
    def get_ghost_position(self, tetromino: Tetromino) -> Tetromino:
        """Calcola la posizione fantasma (dove il pezzo cadrebbe)"""
        ghost = tetromino.copy()
        
        while self.is_valid_position(ghost):
            ghost.move(0, 1)
        
        ghost.move(0, -1)  # Torna alla posizione valida precedente
        return ghost
    
    def get_grid_copy(self) -> List[List[Optional[Tuple[int, int, int]]]]:
        """Restituisce una copia della griglia"""
        return [row[:] for row in self.grid]