"""
Tetris Game - Renderer per la grafica
"""

import pygame
from typing import Optional, Tuple
from .constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, PLAY_AREA_X, PLAY_AREA_Y, 
    PLAY_AREA_WIDTH, PLAY_AREA_HEIGHT, GRID_WIDTH, GRID_HEIGHT, 
    CELL_SIZE, BLACK, WHITE, GRAY, RED
)
from .game import TetrisGame
from .tetromino import Tetromino


class GameRenderer:
    """Gestisce il rendering del gioco Tetris"""
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)
    
    def render(self, game: TetrisGame):
        """Renderizza l'intero schermo di gioco"""
        self.screen.fill(BLACK)
        
        # Disegna la griglia di gioco
        self._draw_game_grid(game)
        
        # Disegna i pezzi posizionati
        self._draw_placed_pieces(game)
        
        # Disegna il pezzo fantasma
        if game.current_piece:
            ghost_piece = game.get_ghost_piece()
            if ghost_piece:
                self._draw_ghost_piece(ghost_piece)
        
        # Disegna il pezzo corrente
        if game.current_piece:
            self._draw_tetromino(game.current_piece)
        
        # Disegna la UI
        self._draw_ui(game)
        
        # Disegna il pezzo successivo
        self._draw_next_piece(game)
        
        # Disegna le schermate di pausa e game over
        if game.paused:
            self._draw_pause_screen()
        elif game.game_over:
            self._draw_game_over_screen(game)
    
    def _draw_game_grid(self, game: TetrisGame):
        """Disegna la griglia di gioco"""
        # Bordo della griglia
        border_rect = pygame.Rect(
            PLAY_AREA_X - 2, PLAY_AREA_Y - 2,
            PLAY_AREA_WIDTH + 4, PLAY_AREA_HEIGHT + 4
        )
        pygame.draw.rect(self.screen, WHITE, border_rect, 2)
        
        # Linee della griglia
        for x in range(GRID_WIDTH + 1):
            start_pos = (PLAY_AREA_X + x * CELL_SIZE, PLAY_AREA_Y)
            end_pos = (PLAY_AREA_X + x * CELL_SIZE, PLAY_AREA_Y + PLAY_AREA_HEIGHT)
            pygame.draw.line(self.screen, GRAY, start_pos, end_pos, 1)
        
        for y in range(GRID_HEIGHT + 1):
            start_pos = (PLAY_AREA_X, PLAY_AREA_Y + y * CELL_SIZE)
            end_pos = (PLAY_AREA_X + PLAY_AREA_WIDTH, PLAY_AREA_Y + y * CELL_SIZE)
            pygame.draw.line(self.screen, GRAY, start_pos, end_pos, 1)
    
    def _draw_placed_pieces(self, game: TetrisGame):
        """Disegna i pezzi già posizionati sulla griglia"""
        grid = game.board.grid
        
        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell is not None:
                    self._draw_cell(x, y, cell)
    
    def _draw_tetromino(self, tetromino: Tetromino, alpha: int = 255):
        """Disegna un tetromino"""
        cells = tetromino.get_cells()
        color = tetromino.color
        
        if alpha < 255:
            # Crea una superficie temporanea per la trasparenza
            temp_surface = pygame.Surface((CELL_SIZE, CELL_SIZE))
            temp_surface.set_alpha(alpha)
            temp_surface.fill(color)
            
            for x, y in cells:
                if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                    screen_x = PLAY_AREA_X + x * CELL_SIZE
                    screen_y = PLAY_AREA_Y + y * CELL_SIZE
                    self.screen.blit(temp_surface, (screen_x, screen_y))
        else:
            for x, y in cells:
                if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                    self._draw_cell(x, y, color)
    
    def _draw_ghost_piece(self, ghost_piece: Tetromino):
        """Disegna il pezzo fantasma (semi-trasparente)"""
        self._draw_tetromino(ghost_piece, alpha=80)
    
    def _draw_cell(self, grid_x: int, grid_y: int, color: Tuple[int, int, int]):
        """Disegna una singola cella"""
        screen_x = PLAY_AREA_X + grid_x * CELL_SIZE
        screen_y = PLAY_AREA_Y + grid_y * CELL_SIZE
        
        # Cella principale
        cell_rect = pygame.Rect(screen_x, screen_y, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, cell_rect)
        
        # Bordo della cella
        pygame.draw.rect(self.screen, WHITE, cell_rect, 1)
    
    def _draw_ui(self, game: TetrisGame):
        """Disegna l'interfaccia utente (punteggio, livello, ecc.)"""
        ui_x = 50
        ui_y = 50
        line_height = 30
        
        # Punteggio
        score_text = self.font_medium.render(f"Punteggio: {game.score}", True, WHITE)
        self.screen.blit(score_text, (ui_x, ui_y))
        
        # Livello
        level_text = self.font_medium.render(f"Livello: {game.level}", True, WHITE)
        self.screen.blit(level_text, (ui_x, ui_y + line_height))
        
        # Linee eliminate
        lines_text = self.font_medium.render(f"Linee: {game.lines_cleared}", True, WHITE)
        self.screen.blit(lines_text, (ui_x, ui_y + line_height * 2))
        
        # Controlli
        controls_y = ui_y + line_height * 4
        control_texts = [
            "Controlli:",
            "← → : Movimento",
            "↓ : Caduta veloce",
            "Spazio : Caduta istantanea",
            "↑ : Rotazione",
            "P : Pausa",
            "R : Riavvia"
        ]
        
        for i, text in enumerate(control_texts):
            font = self.font_medium if i == 0 else self.font_small
            color = WHITE if i == 0 else GRAY
            control_text = font.render(text, True, color)
            self.screen.blit(control_text, (ui_x, controls_y + i * 20))
    
    def _draw_next_piece(self, game: TetrisGame):
        """Disegna il pezzo successivo"""
        if not game.next_piece:
            return
        
        next_x = WINDOW_WIDTH - 150
        next_y = 50
        
        # Titolo
        title_text = self.font_medium.render("Prossimo:", True, WHITE)
        self.screen.blit(title_text, (next_x, next_y))
        
        # Area del pezzo successivo
        preview_rect = pygame.Rect(next_x, next_y + 30, 100, 80)
        pygame.draw.rect(self.screen, BLACK, preview_rect)
        pygame.draw.rect(self.screen, WHITE, preview_rect, 2)
        
        # Disegna il pezzo successivo (ridimensionato)
        shape = game.next_piece.current_shape
        cell_size = 15
        start_x = next_x + 20
        start_y = next_y + 40
        
        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell != '.' and cell != ' ':
                    x = start_x + col_idx * cell_size
                    y = start_y + row_idx * cell_size
                    
                    cell_rect = pygame.Rect(x, y, cell_size, cell_size)
                    pygame.draw.rect(self.screen, game.next_piece.color, cell_rect)
                    pygame.draw.rect(self.screen, WHITE, cell_rect, 1)
    
    def _draw_pause_screen(self):
        """Disegna la schermata di pausa"""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font_large.render("PAUSA", True, WHITE)
        text_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(pause_text, text_rect)
        
        continue_text = self.font_medium.render("Premi P per continuare", True, WHITE)
        continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
        self.screen.blit(continue_text, continue_rect)
    
    def _draw_game_over_screen(self, game: TetrisGame):
        """Disegna la schermata di game over"""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
        self.screen.blit(game_over_text, text_rect)
        
        final_score_text = self.font_medium.render(f"Punteggio finale: {game.score}", True, WHITE)
        score_rect = final_score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(final_score_text, score_rect)
        
        restart_text = self.font_medium.render("Premi R per riavviare o ESC per uscire", True, WHITE)
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)