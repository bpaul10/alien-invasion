"""
Program Name: Ultra Alien Invasion
Author: Bernard Paul
Purpose: will displays the player's health, abilities, score, and level.
Starter Code Links: None
Date Updated: 12/18/26
"""

import pygame

class HUD:
    """Manage and display the game's display"""
    def __init__(self, ai_game):
        """initialize the HUD"""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.settings = ai_game.settings
     

        #font settings for displaying the score and level
        
        self.font = pygame.font.SysFont(None, 32)
        self.large_font = pygame.font.SysFont(None, 48)
        self.white = (255, 255, 255)
        self.green  = (0, 255, 0)
        self.orange = (255, 160, 0)
        self.red = (255, 0, 0)
        self.gray = (128, 128, 128)
 
    def draw_health_bar(self):
        """draw the health bar on the screen"""
 
        bar_x = 20
        bar_y = 20
        bar_width = 200
        bar_height = 20

        pygame.draw.rect(self.screen, self.gray, (bar_x, bar_y, bar_width, bar_height))
        health_percentage = self.ai_game.ship.health / self.settings.ship_health
        health_width = int(bar_width * health_percentage)

        if health_percentage > 0.5:
            color = self.green
        elif health_percentage > 0.2:
            color = self.orange

        else:
            color = self.red

        pygame.draw.rect(self.screen, color, (bar_x, bar_y, health_width, bar_height))
        pygame.draw.rect(self.screen, self.white, (bar_x, bar_y, bar_width, bar_height), 2)
        health_text = self.font.render(f"Health: {self.ai_game.ship.health}/{self.settings.ship_health}", True, self.white)
        self.screen.blit(health_text, (20, 55))

    def draw_abilities(self):
        """draw the abilities on the screen"""
        ship = self.ai_game.ship
        shield_status = ("activated" if ship.shield_active else "Not activated")
        triple_status = ("activated" if ship.triple_shot_active else "Not activated")

        shield_text = self.font.render(f"Shield: {shield_status}", True, self.settings.shield_color)
        triple_text = self.font.render(f"Triple Shot: {triple_status}", True, (200, 100, 255))
        self.screen.blit(shield_text, (20, 90))
        self.screen.blit(triple_text, (20, 120))

    def draw_score(self):
        """Display the player's current score."""

        score_text = self.font.render(
            f"Score: {self.ai_game.score}",
            True,
            self.white
        )

        self.screen.blit(
            score_text,
            (self.screen.get_width() - 170, 20)
        )

    def draw_level(self):
        """Display the current game level."""

        level_text = self.font.render(
            f"Level: {self.ai_game.level}",
            True,
            self.white
        )

        self.screen.blit(
            level_text,
            (self.screen.get_width() - 170, 55)
        )

    def draw(self):
        """Draw all HUD elements."""

        self.draw_health_bar()
        self.draw_abilities()
        self.draw_score()
        self.draw_level()