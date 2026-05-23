import pygame
import os

from src.player import Player
from src.board import Board
from src.sound_manager import SoundManager
from src.ui import UI
from src.utils import load_words, save_leaderboard

class Game:
    def __init__(self):
        pygame.init()
        self.screen_width = 1200
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Advanced Dynamic Memory Card Game")

        try:
            self.font = pygame.font.SysFont("segoeui", 28)
            self.ui_font = pygame.font.SysFont("arial", 32, bold=True)
        except:
            self.font = pygame.font.Font(None, 28)
            self.ui_font = pygame.font.Font(None, 32)

        self.clock = pygame.time.Clock()
        
        # State Management
        self.state = "REGISTER_P1" # REGISTER_P1, REGISTER_P2, PLAYING
        self.input_text = ""
        self.error_msg = ""
        
        self.players = []
        self.current_turn = 0
        
        self.sounds = SoundManager()
        self.ui = UI(self.ui_font)
        
        self.bg_color = (235, 245, 255)
        
        self.flipped_cards = []
        self.waiting_time = 0
        self.is_waiting = False
        self.game_over = False

    def init_game(self):
        # Validate Words
        word_pairs = load_words(os.path.join("data", "words.json"))
        
        # Ensure minimum 4 pairs
        while len(word_pairs) < 4:
            word_pairs.append({"english": f"Empty {len(word_pairs)}", "vietnamese": f"Trống {len(word_pairs)}"})
            
        # Maximum 15 pairs
        word_pairs = word_pairs[:15]
            
        self.board = Board(word_pairs, max_visible_pairs=9)
        self.board.calculate_layout(self.screen_width, self.screen_height, y_offset=130)

    def _switch_turn(self):
        self.current_turn = 1 - self.current_turn

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            if self.state in ["REGISTER_P1", "REGISTER_P2"]:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        name = self.input_text.strip()
                        if not name:
                            name = "Player 1" if self.state == "REGISTER_P1" else "Player 2"
                            
                        # Validate exactly different names
                        if self.state == "REGISTER_P2" and name.lower() == self.players[0].name.lower():
                            self.error_msg = "Name must be different from Player 1!"
                            continue
                            
                        self.error_msg = ""
                        self.players.append(Player(name))
                        self.input_text = ""
                        
                        if self.state == "REGISTER_P1":
                            self.state = "REGISTER_P2"
                        else:
                            self.state = "PLAYING"
                            self.init_game() # Init logic now
                    elif event.key == pygame.K_BACKSPACE:
                        self.input_text = self.input_text[:-1]
                        self.error_msg = ""
                    else:
                        self.input_text += event.unicode
                        self.error_msg = ""
            
            elif self.state == "PLAYING":
                if self.game_over:
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        # Soft Reset
                        self.current_turn = 0
                        self.flipped_cards = []
                        self.waiting_time = 0
                        self.is_waiting = False
                        self.game_over = False
                        for p in self.players:
                            p.score = 0
                        self.init_game()
                elif event.type == pygame.MOUSEBUTTONDOWN and not self.is_waiting:
                    card = self.board.handle_click(event.pos)
                    if card and len(self.flipped_cards) < 2:
                        card.flipped = True
                        self.flipped_cards.append(card)
                        self.sounds.play('flip')
                        
                        if len(self.flipped_cards) == 2:
                            self.is_waiting = True
                            self.waiting_time = pygame.time.get_ticks()
        return True

    def check_match(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.waiting_time > 1000: # Wait 1000ms
            card1, card2 = self.flipped_cards
            if card1.pair_id == card2.pair_id:
                card1.matched = True
                card2.matched = True
                self.players[self.current_turn].add_score(10)
                self.sounds.play('match')
                
                # Remove matched cards. Only add new and shuffle layout if threshold met.
                did_refill = self.board.remove_matched_and_add_new()
                if did_refill:
                    self.sounds.play('shuffle')
                    self.board.calculate_layout(self.screen_width, self.screen_height, y_offset=130)
            else:
                card1.flipped = False
                card2.flipped = False
                self._switch_turn()
                self.sounds.play('wrong')
                
            self.flipped_cards = []
            self.is_waiting = False

    def check_game_over(self):
        if not self.game_over and len(self.board.cards) == 0:
            self.game_over = True
            self.sounds.play('win')
            self.sounds.play('victory')
            save_leaderboard([{"name": p.name, "score": p.score} for p in self.players], 
                             os.path.join("saves", "leaderboard.json"))

    def update(self):
        if self.state == "PLAYING":
            if self.is_waiting:
                self.check_match()
            self.check_game_over()

    def draw(self):
        if self.state in ["REGISTER_P1", "REGISTER_P2"]:
            self.ui.draw_registration(self.screen, self.state, self.input_text, self.error_msg)
        elif self.state == "PLAYING":
            self.screen.fill(self.bg_color)
            self.ui.draw_score(self.screen, self.players[0], self.players[1], self.current_turn)
            self.board.draw(self.screen, self.font)
            
            if self.game_over:
                p1_score = self.players[0].score
                p2_score = self.players[1].score
                if p1_score > p2_score:
                    winner = self.players[0]
                elif p2_score > p1_score:
                    winner = self.players[1]
                else:
                    winner = Player("Draw")
                self.ui.draw_game_over(self.screen, winner)
            
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()

