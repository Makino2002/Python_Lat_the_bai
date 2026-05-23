import pygame
import os

class SoundManager:
    def __init__(self):
        try:
            pygame.mixer.init()
            self.mixer_ready = True
        except pygame.error:
            print("Audio processing not available.")
            self.mixer_ready = False
            
        self.sounds = {}
        if self.mixer_ready:
            self._load_sound('flip', 'assets/sounds/flip.wav')
            self._load_sound('match', 'assets/sounds/match.mp3')
            self._load_sound('win', 'assets/sounds/win.wav')

    def _load_sound(self, name, path):
        if os.path.exists(path):
            try:
                self.sounds[name] = pygame.mixer.Sound(path)
            except pygame.error:
                self.sounds[name] = None
        else:
            self.sounds[name] = None
            # print(f"Warning: Sound asset {path} not found.")

    def play(self, name):
        if self.mixer_ready and name in self.sounds and self.sounds[name]:
            self.sounds[name].play()
