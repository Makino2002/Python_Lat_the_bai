import pygame

class UI:
    def __init__(self, font):
        self.font = font

    def draw_score(self, surface, player1, player2, current_turn):
        # Draw Registration Screen (Handled externally, but keeping methods clean)
        pass

    def draw_registration(self, surface, state, input_text, error_msg=""):
        surface.fill((30, 30, 40))
        
        title = self.font.render("MEMORY CARD GAME", True, (255, 255, 255))
        surface.blit(title, (surface.get_width() // 2 - title.get_width() // 2, 100))

        prompt_text = "Enter Player 1 Name:" if state == "REGISTER_P1" else "Enter Player 2 Name:"
        prompt = self.font.render(prompt_text, True, (200, 200, 200))
        surface.blit(prompt, (surface.get_width() // 2 - prompt.get_width() // 2, 300))

        # Input box
        input_rect = pygame.Rect(surface.get_width() // 2 - 200, 360, 400, 60)
        pygame.draw.rect(surface, (50, 50, 60), input_rect)
        
        border_color = (200, 200, 200) if not error_msg else (255, 50, 50)
        pygame.draw.rect(surface, border_color, input_rect, 3)

        text_surf = self.font.render(input_text, True, (255, 255, 255))
        surface.blit(text_surf, (input_rect.x + 10, input_rect.y + 15))
        
        if error_msg:
            err_surf = self.font.render(error_msg, True, (255, 100, 100))
            surface.blit(err_surf, (surface.get_width() // 2 - err_surf.get_width() // 2, 430))

        instruction = self.font.render("Press ENTER to continue", True, (100, 100, 100))
        surface.blit(instruction, (surface.get_width() // 2 - instruction.get_width() // 2, 480))

    def draw_score(self, surface, player1, player2, current_turn):
        # Draw P1 score
        p1_color = (0, 50, 200) if current_turn == 0 else (120, 120, 120)
        p1_text = self.font.render(f"{player1.name}: {player1.score}", True, p1_color)
        surface.blit(p1_text, (50, 40))

        # Draw P2 score
        p2_color = (0, 50, 200) if current_turn == 1 else (120, 120, 120)
        p2_text = self.font.render(f"{player2.name}: {player2.score}", True, p2_color)
        surface.blit(p2_text, (surface.get_width() - p2_text.get_width() - 50, 40))

        # Draw Current Turn Centered
        turn_name = player1.name if current_turn == 0 else player2.name
        turn_text = self.font.render(f"Turn: {turn_name}", True, (200, 50, 50))
        surface.blit(turn_text, (surface.get_width() // 2 - turn_text.get_width() // 2, 40))

    def draw_game_over(self, surface, winner):
        # Semi-transparent overlay
        overlay = pygame.Surface((surface.get_width(), surface.get_height()))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        surface.blit(overlay, (0, 0))

        # Wining Text
        text_str = f"Game Over! {winner.name} Wins!"
        if winner.name == "Draw":
            text_str = "Game Over! It's a Draw!"

        text = self.font.render(text_str, True, (255, 230, 0))
        rect = text.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 - 30))
        surface.blit(text, rect)
        
        # Replay instruction
        replay_text = self.font.render("Press SPACE to Play Again", True, (255, 255, 255))
        replay_rect = replay_text.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 + 30))
        surface.blit(replay_text, replay_rect)
