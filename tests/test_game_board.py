"""
Test per la classe GameBoard
"""

import unittest
import sys
import os

# Aggiungi il percorso src al path per gli import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tetris.game_board import GameBoard
from tetris.tetromino import Tetromino
from tetris.constants import GRID_WIDTH, GRID_HEIGHT


class TestGameBoard(unittest.TestCase):
    """Test per la classe GameBoard"""
    
    def setUp(self):
        """Setup per ogni test"""
        self.board = GameBoard()
    
    def test_initialization(self):
        """Testa l'inizializzazione della board"""
        self.assertEqual(len(self.board.grid), GRID_HEIGHT)
        self.assertEqual(len(self.board.grid[0]), GRID_WIDTH)
        self.assertEqual(self.board.lines_cleared, 0)
        
        # Verifica che la griglia sia vuota
        for row in self.board.grid:
            for cell in row:
                self.assertIsNone(cell)
    
    def test_is_valid_position(self):
        """Testa la validazione delle posizioni"""
        tetromino = Tetromino('O')  # Pezzo 2x2
        
        # Posizione valida
        tetromino.x = 0
        tetromino.y = 0
        self.assertTrue(self.board.is_valid_position(tetromino))
        
        # Posizione fuori dai limiti (sinistra)
        tetromino.x = -1
        self.assertFalse(self.board.is_valid_position(tetromino))
        
        # Posizione fuori dai limiti (destra)
        tetromino.x = GRID_WIDTH - 1
        self.assertFalse(self.board.is_valid_position(tetromino))
        
        # Posizione fuori dai limiti (sotto)
        tetromino.x = 0
        tetromino.y = GRID_HEIGHT - 1
        self.assertFalse(self.board.is_valid_position(tetromino))
    
    def test_place_tetromino(self):
        """Testa il posizionamento di un tetromino"""
        tetromino = Tetromino('O')
        tetromino.x = 0
        tetromino.y = 0
        
        self.board.place_tetromino(tetromino)
        
        # Verifica che le celle siano occupate
        cells = tetromino.get_cells()
        for x, y in cells:
            if y >= 0:
                self.assertEqual(self.board.grid[y][x], tetromino.color)
    
    def test_clear_lines(self):
        """Testa la cancellazione delle linee complete"""
        # Riempi una linea completamente
        for x in range(GRID_WIDTH):
            self.board.grid[GRID_HEIGHT - 1][x] = (255, 255, 255)  # Colore bianco
        
        lines_cleared = self.board.clear_lines()
        
        self.assertEqual(lines_cleared, 1)
        self.assertEqual(self.board.lines_cleared, 1)
        
        # Verifica che la linea sia stata rimossa e sostituita con una vuota in cima
        for cell in self.board.grid[0]:
            self.assertIsNone(cell)
    
    def test_is_game_over(self):
        """Testa la condizione di game over"""
        # Board vuota - nessun game over
        self.assertFalse(self.board.is_game_over())
        
        # Metti un pezzo nella prima riga
        self.board.grid[0][0] = (255, 0, 0)  # Colore rosso
        self.assertTrue(self.board.is_game_over())
    
    def test_get_ghost_position(self):
        """Testa il calcolo della posizione fantasma"""
        tetromino = Tetromino('I')
        tetromino.x = 0
        tetromino.y = 0
        
        ghost = self.board.get_ghost_position(tetromino)
        
        # Il pezzo fantasma dovrebbe essere alla stessa x ma y più in basso
        self.assertEqual(ghost.x, tetromino.x)
        self.assertGreaterEqual(ghost.y, tetromino.y)
    
    def test_get_grid_copy(self):
        """Testa la copia della griglia"""
        # Modifica la griglia originale
        self.board.grid[0][0] = (255, 0, 0)
        
        grid_copy = self.board.get_grid_copy()
        
        # Verifica che sia una copia
        self.assertEqual(grid_copy[0][0], self.board.grid[0][0])
        
        # Modifica la copia e verifica che l'originale non cambi
        grid_copy[0][1] = (0, 255, 0)
        self.assertNotEqual(grid_copy[0][1], self.board.grid[0][1])


if __name__ == '__main__':
    unittest.main()