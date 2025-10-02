"""
Tetris Game - Logica principale del gioco
"""

import pygame
import random
from typing import Optional
from .constants import (
    INITIAL_FALL_SPEED, FAST_FALL_SPEED, LEVEL_SPEED_INCREASE, POINTS_PER_LINE
)
from .tetromino import Tetromino
from .game_board import GameBoard


class TetrisGame:
    """Classe principale che gestisce la logica del gioco Tetris"""
    
    def __init__(self):
        self.board = GameBoard()
        self.current_piece: Optional[Tetromino] = None
        self.next_piece: Optional[Tetromino] = None
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_time = 0
        self.fall_speed = INITIAL_FALL_SPEED
        self.game_over = False
        self.paused = False
        
        # Genera il primo pezzo
        self._spawn_new_piece()
    
    def _spawn_new_piece(self):
        """Genera un nuovo pezzo"""
        if self.next_piece is None:
            self.next_piece = Tetromino()
        
        self.current_piece = self.next_piece
        self.next_piece = Tetromino()
        
        # Verifica se il gioco è finito
        if not self.board.is_valid_position(self.current_piece):
            self.game_over = True
    
    def _calculate_level(self):
        """Calcola il livello basato sulle linee eliminate"""
        new_level = (self.lines_cleared // 10) + 1
        if new_level > self.level:
            self.level = new_level
            self.fall_speed = max(FAST_FALL_SPEED, 
                                INITIAL_FALL_SPEED - (self.level - 1) * LEVEL_SPEED_INCREASE)
    
    def _calculate_score(self, lines_cleared: int):
        """Calcola il punteggio basato sulle linee eliminate"""
        if lines_cleared > 0:
            base_points = POINTS_PER_LINE.get(lines_cleared, 0)
            self.score += base_points * self.level
    
    def update(self, dt: int):
        """Aggiorna lo stato del gioco"""
        if self.game_over or self.paused:
            return
        
        self.fall_time += dt
        
        # Il pezzo cade automaticamente
        if self.fall_time >= self.fall_speed:
            self.move_piece(0, 1)
            self.fall_time = 0
    
    def move_piece(self, dx: int, dy: int) -> bool:
        """Muove il pezzo corrente"""
        if not self.current_piece:
            return False
        
        # Crea una copia del pezzo per testare il movimento
        test_piece = self.current_piece.copy()
        test_piece.move(dx, dy)
        
        if self.board.is_valid_position(test_piece):
            self.current_piece.move(dx, dy)
            return True
        elif dy > 0:  # Se il pezzo non può cadere più in basso
            self._lock_piece()
            return False
        
        return False
    
    def rotate_piece(self) -> bool:
        """Ruota il pezzo corrente"""
        if not self.current_piece:
            return False
        
        # Crea una copia del pezzo per testare la rotazione
        test_piece = self.current_piece.copy()
        test_piece.rotate()
        
        # Prova anche con degli spostamenti per il wall kick
        kick_offsets = [(0, 0), (-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1)]
        
        for dx, dy in kick_offsets:
            test_piece.x = self.current_piece.x + dx
            test_piece.y = self.current_piece.y + dy
            
            if self.board.is_valid_position(test_piece):
                self.current_piece.rotation = test_piece.rotation
                self.current_piece.x = test_piece.x
                self.current_piece.y = test_piece.y
                return True
        
        return False
    
    def hard_drop(self):
        """Fa cadere il pezzo istantaneamente"""
        if not self.current_piece:
            return
        
        dropped_lines = 0
        while self.move_piece(0, 1):
            dropped_lines += 1
        
        # Bonus punti per hard drop
        self.score += dropped_lines * 2
    
    def _lock_piece(self):
        """Blocca il pezzo corrente sulla griglia"""
        if not self.current_piece:
            return
        
        self.board.place_tetromino(self.current_piece)
        
        # Controlla e rimuovi le linee complete
        lines_cleared = self.board.clear_lines()
        self.lines_cleared += lines_cleared
        
        # Aggiorna punteggio e livello
        self._calculate_score(lines_cleared)
        self._calculate_level()
        
        # Genera un nuovo pezzo
        self._spawn_new_piece()
    
    def get_ghost_piece(self) -> Optional[Tetromino]:
        """Restituisce la posizione fantasma del pezzo corrente"""
        if not self.current_piece:
            return None
        
        return self.board.get_ghost_position(self.current_piece)
    
    def pause(self):
        """Mette in pausa o riprende il gioco"""
        self.paused = not self.paused
    
    def reset(self):
        """Riavvia il gioco"""
        self.__init__()
    
    def get_game_state(self) -> dict:
        """Restituisce lo stato attuale del gioco"""
        return {
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'game_over': self.game_over,
            'paused': self.paused,
            'grid': self.board.get_grid_copy(),
            'current_piece': self.current_piece,
            'next_piece': self.next_piece,
            'ghost_piece': self.get_ghost_piece()
        }