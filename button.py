"""
Program Name: Ultra Alien Invasion
Author: Bernard Paul
Purpose: Creates clickable buttons for starting and restarting the game.
Starter Code Links: None
Date Updated: 12/18/26

"""

import pygame

class Button:
    """Create and manage the game buttons"""
    def __init__(self, ai_game, message):
        """will initialize the button looks and position"""

        self.screen = ai_game.screen
        self.screen_rect= self.screen.get_rect()
        self.width  =220 
        self.hieght = 60
        self.button_color = (0, 255, 40)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)
        self.rect = pygame.Rect(0, 0, self.width, self.hieght)
        self.rect.center = self.screen_rect.center
        self.set_message(message)

    def set_message(self, message):
        """will prepare the button for the displayh """
        self.message = message
        self.msg_image = self.font.render(self.message, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """draw the button and the text"""
        pygame.draw.rect(self.screen, self.button_color, self.rect)
        pygame.draw.rect(self.screen, (255, 255, 255), self.rect, 3)
        self.screen.blit(self.msg_image, self.msg_image_rect)