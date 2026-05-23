import pygame
import random
import math
from src.card import Card

class Board:
    def __init__(self, word_pairs, max_visible_pairs=9):
        self.card_width = 120
        self.card_height = 160
        self.margin = 20
        self.cols = 6
        
        self.waiting_pairs = list(word_pairs)
        self.cards = []
        self.pair_counter = 0
        self.max_visible_pairs = max_visible_pairs
        self.removed_pairs_counter = 0
        
        # Add initial pairs
        initial_pairs = min(max_visible_pairs, len(self.waiting_pairs))
        for _ in range(initial_pairs):
            self.add_pair_to_board()
            
        self.shuffle_board()

    def add_pair_to_board(self):
        if self.waiting_pairs:
            pair = self.waiting_pairs.pop(0)
            self.cards.append(Card(pair['english'], self.pair_counter))
            self.cards.append(Card(pair['vietnamese'], self.pair_counter))
            self.pair_counter += 1

    def remove_matched_and_add_new(self):
        matched_cards = [c for c in self.cards if c.matched]
        if not matched_cards:
            return False
            
        self.removed_pairs_counter += len(matched_cards) // 2
        
        # Remove matched cards completely
        self.cards = [c for c in self.cards if not c.matched]
        
        # Only add new cards and shuffle if removed > 7
        if self.removed_pairs_counter > 7 and self.waiting_pairs:
            current_pairs = len(self.cards) // 2
            needed_pairs = self.max_visible_pairs - current_pairs
            
            while needed_pairs > 0 and self.waiting_pairs:
                self.add_pair_to_board()
                needed_pairs -= 1
            
            self.shuffle_board()
            self.removed_pairs_counter = 0
            return True
            
        return False

    def shuffle_board(self):
        random.shuffle(self.cards)

    def calculate_layout(self, screen_width, screen_height, y_offset=120):
        total_cards = len(self.cards)
        if total_cards == 0:
            return
            
        rows = math.ceil(total_cards / self.cols)
        
        # Calculate centered starting point
        total_width = self.cols * self.card_width + (self.cols - 1) * self.margin
        start_x = (screen_width - total_width) // 2
        start_y = y_offset

        for idx, card in enumerate(self.cards):
            row = idx // self.cols
            col = idx % self.cols
            
            x = start_x + col * (self.card_width + self.margin)
            y = start_y + row * (self.card_height + self.margin)
            
            card.rect.topleft = (x, y)

    def draw(self, surface, font, back_image=None):
        for card in self.cards:
            card.draw(surface, font, back_image)

    def handle_click(self, pos):
        for card in self.cards:
            if card.rect.collidepoint(pos) and not card.flipped and not card.matched:
                return card
        return None
