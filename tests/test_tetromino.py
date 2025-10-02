"""
Test per la classe Tetromino
"""

import unittest
import sys
import os

# Aggiungi il percorso src al path per gli import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tetris.tetromino import Tetromino
from tetris.constants import TETROMINO_SHAPES, TETROMINO_COLORS


class TestTetromino(unittest.TestCase):
    """Test per la classe Tetromino"""
    
    def setUp(self):
        """Setup per ogni test"""
        self.tetromino = Tetromino('I')
    
    def test_initialization(self):
        """Testa l'inizializzazione del tetromino"""
        self.assertEqual(self.tetromino.shape_type, 'I')
        self.assertEqual(self.tetromino.color, TETROMINO_COLORS['I'])
        self.assertEqual(self.tetromino.rotation, 0)
        self.assertEqual(self.tetromino.x, 3)
        self.assertEqual(self.tetromino.y, 0)
    
    def test_random_initialization(self):
        """Testa l'inizializzazione random"""
        tetromino = Tetromino()
        self.assertIn(tetromino.shape_type, TETROMINO_SHAPES.keys())
    
    def test_current_shape(self):
        """Testa il getter della forma attuale"""
        expected_shape = TETROMINO_SHAPES['I'][0]
        self.assertEqual(self.tetromino.current_shape, expected_shape)
    
    def test_rotation(self):
        """Testa la rotazione del tetromino"""
        initial_rotation = self.tetromino.rotation
        self.tetromino.rotate()
        self.assertEqual(self.tetromino.rotation, (initial_rotation + 1) % len(self.tetromino.shapes))
    
    def test_movement(self):
        """Testa il movimento del tetromino"""
        initial_x, initial_y = self.tetromino.x, self.tetromino.y
        self.tetromino.move(1, 2)
        self.assertEqual(self.tetromino.x, initial_x + 1)
        self.assertEqual(self.tetromino.y, initial_y + 2)
    
    def test_get_cells(self):
        """Testa il calcolo delle celle occupate"""
        cells = self.tetromino.get_cells()
        self.assertIsInstance(cells, list)
        self.assertTrue(len(cells) > 0)
        
        # Verifica che tutte le celle siano tuple di interi
        for cell in cells:
            self.assertIsInstance(cell, tuple)
            self.assertEqual(len(cell), 2)
            self.assertIsInstance(cell[0], int)
            self.assertIsInstance(cell[1], int)
    
    def test_copy(self):
        """Testa la copia del tetromino"""
        self.tetromino.move(2, 3)
        self.tetromino.rotate()
        
        copy_tetromino = self.tetromino.copy()
        
        self.assertEqual(copy_tetromino.shape_type, self.tetromino.shape_type)
        self.assertEqual(copy_tetromino.rotation, self.tetromino.rotation)
        self.assertEqual(copy_tetromino.x, self.tetromino.x)
        self.assertEqual(copy_tetromino.y, self.tetromino.y)
        
        # Verifica che sia una copia indipendente
        copy_tetromino.move(1, 1)
        self.assertNotEqual(copy_tetromino.x, self.tetromino.x)
        self.assertNotEqual(copy_tetromino.y, self.tetromino.y)


if __name__ == '__main__':
    unittest.main()