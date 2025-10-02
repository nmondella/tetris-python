"""
Tetris Game - Applicazione principale
"""

import pygame
import sys
from src.tetris.game import TetrisGame
from src.tetris.renderer import GameRenderer
from src.tetris.constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS


class TetrisApp:
    """Applicazione principale del gioco Tetris"""
    
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Tetris - Python")
        
        self.clock = pygame.time.Clock()
        self.game = TetrisGame()
        self.renderer = GameRenderer(self.screen)
        
        self.running = True
        self.keys_pressed = set()
        
        # Controlli per la ripetizione dei tasti
        self.key_repeat_delay = 150  # millisecondi prima della prima ripetizione
        self.key_repeat_interval = 50  # millisecondi tra le ripetizioni
        self.key_timers = {}
    
    def handle_events(self):
        """Gestisce tutti gli eventi di input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
                self.keys_pressed.add(event.key)
                self.key_timers[event.key] = 0
            
            elif event.type == pygame.KEYUP:
                if event.key in self.keys_pressed:
                    self.keys_pressed.remove(event.key)
                if event.key in self.key_timers:
                    del self.key_timers[event.key]
    
    def _handle_keydown(self, key):
        """Gestisce la pressione dei tasti"""
        if key == pygame.K_ESCAPE:
            self.running = False
        
        elif key == pygame.K_p:
            self.game.pause()
        
        elif key == pygame.K_r:
            self.game.reset()
        
        elif not self.game.game_over and not self.game.paused:
            if key == pygame.K_LEFT:
                self.game.move_piece(-1, 0)
            
            elif key == pygame.K_RIGHT:
                self.game.move_piece(1, 0)
            
            elif key == pygame.K_DOWN:
                if self.game.move_piece(0, 1):
                    self.game.score += 1  # Punto bonus per movimento in basso
            
            elif key == pygame.K_UP:
                self.game.rotate_piece()
            
            elif key == pygame.K_SPACE:
                self.game.hard_drop()
    
    def _handle_key_repeat(self, dt):
        """Gestisce la ripetizione dei tasti premuti"""
        if self.game.game_over or self.game.paused:
            return
        
        for key in list(self.key_timers.keys()):
            if key in self.keys_pressed:
                self.key_timers[key] += dt
                
                # Solo per i tasti di movimento laterale
                if key in [pygame.K_LEFT, pygame.K_RIGHT]:
                    if self.key_timers[key] >= self.key_repeat_delay:
                        # Calcola se è tempo di ripetere
                        time_since_delay = self.key_timers[key] - self.key_repeat_delay
                        if time_since_delay % self.key_repeat_interval < dt:
                            if key == pygame.K_LEFT:
                                self.game.move_piece(-1, 0)
                            elif key == pygame.K_RIGHT:
                                self.game.move_piece(1, 0)
                
                # Per il tasto di caduta veloce
                elif key == pygame.K_DOWN:
                    if self.key_timers[key] >= 100:  # Caduta veloce ogni 100ms
                        if self.game.move_piece(0, 1):
                            self.game.score += 1
                        self.key_timers[key] = 0
    
    def update(self, dt):
        """Aggiorna lo stato del gioco"""
        self._handle_key_repeat(dt)
        self.game.update(dt)
    
    def render(self):
        """Renderizza il gioco"""
        self.renderer.render(self.game)
        pygame.display.flip()
    
    def run(self):
        """Loop principale del gioco"""
        print("Avvio Tetris...")
        print("Controlli:")
        print("  ← → : Movimento laterale")
        print("  ↓ : Caduta veloce")
        print("  ↑ : Rotazione")
        print("  Spazio : Caduta istantanea")
        print("  P : Pausa")
        print("  R : Riavvia")
        print("  ESC : Esci")
        print("\nBuon divertimento!")
        
        while self.running:
            dt = self.clock.tick(FPS)
            
            self.handle_events()
            self.update(dt)
            self.render()
        
        pygame.quit()
        sys.exit()


def main():
    """Funzione principale"""
    try:
        app = TetrisApp()
        app.run()
    except Exception as e:
        print(f"Errore durante l'esecuzione del gioco: {e}")
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()