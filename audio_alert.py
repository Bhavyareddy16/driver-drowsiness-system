import pygame
import threading
import os

class AudioAlertSystem:
    def __init__(self, sound_file="alarm.wav"):
        self.sound_file = sound_file
        self.is_playing = False
        
        # Initialize pygame mixer securely
        try:
            pygame.mixer.init()
            if os.path.exists(self.sound_file):
                self.alarm_sound = pygame.mixer.Sound(self.sound_file)
            else:
                self.alarm_sound = None
                print(f"Warning: {self.sound_file} not found. Run setup_assets.py first.")
        except Exception as e:
            print(f"Error initializing Pygame Audio: {e}")
            self.alarm_sound = None

    def play_alarm(self):
        """Plays the alarm sound indefinitely until stop() is called"""
        if not self.is_playing and self.alarm_sound:
            self.alarm_sound.play(-1) # -1 means loop indefinitely
            self.is_playing = True

    def stop_alarm(self):
        """Stops the alarm sound"""
        if self.is_playing and self.alarm_sound:
            self.alarm_sound.stop()
            self.is_playing = False
