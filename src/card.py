import pygame

class Card:
    def __init__(self, text, pair_id):
        self.text = text
        self.pair_id = pair_id
        self.flipped = False
        self.matched = False
        self.rect = pygame.Rect(0, 0, 120, 160)

    def draw(self, surface, font, back_image=None):
        if self.matched:
            return  # Make the card disappear completely
            
        if self.flipped:
            # Draw front side
            pygame.draw.rect(surface, (255, 255, 255), self.rect, border_radius=10)
            pygame.draw.rect(surface, (50, 50, 50), self.rect, 2, border_radius=10)
            
            # Render word using fallback font avoiding crashes for non-english characters when pygame font is limited
            try:
                text_surface = font.render(self.text, True, (0, 0, 0))
            except Exception:
                # Basic fallback
                text_surface = font.render("TXT", True, (0, 0, 0))

            text_rect = text_surface.get_rect(center=self.rect.center)
            surface.blit(text_surface, text_rect)
        else:
            # Draw back side
            if back_image:
                scaled_image = pygame.transform.scale(back_image, (self.rect.width, self.rect.height))
                surface.blit(scaled_image, self.rect)
                pygame.draw.rect(surface, (50, 50, 50), self.rect, 2, border_radius=10)
            else:
                pygame.draw.rect(surface, (100, 150, 220), self.rect, border_radius=10)
                pygame.draw.rect(surface, (50, 50, 50), self.rect, 2, border_radius=10)
