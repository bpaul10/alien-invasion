"""
Program: alien_fleet.py
Author: Bernard Paul
Purpose: this will manage the alien fleet and how it moves and drops down the screen
starter link: none
date updated: 11/29/26
"""

import pygame 
from alien import Alien

class AlienFleet:
    """this will be the manager for the creation and the movement of the alien fleet"""

    def __init__(self, ai_game):
        """initialize the alien fleet and the sprite group"""
        self.ai_game = ai_game
        self.settings = ai_game.settings
        self.aliens = pygame.sprite.Group()
        self.create_fleet()


    def create_fleet(self):
        """Create a new fleet of aliens."""

        self.aliens.empty()

        alien = Alien(self.ai_game)
        alien_width, alien_height = alien.rect.size

        # Leave room for the player's ship at the bottom.
        available_width = self.settings.screen_width - (2 * alien_width)
        available_height = (
            self.settings.screen_height
            - self.ai_game.ship.rect.height
            - (4 * alien_height)
        )

        columns = available_width // (2 * alien_width)
        rows = available_height // (2 * alien_height)

        for row in range(int(rows)):
            for column in range(int(columns)):
                self._create_alien(
                    column,
                    row,
                    alien_width,
                    alien_height
                )


    def _create_alien(self, column, row, alien_width, alien_height):
        """make and position an individual alien."""

        alien = Alien(self.ai_game)

        alien.x = alien_width + (2 * alien_width * column)
        alien.y = alien_height + (2 * alien_height * row)

        alien.rect.x = alien.x
        alien.rect.y = alien.y

        self.aliens.add(alien)


    def update(self):
        """will move the fleet if it touches the edge of the screen"""
        self._check_fleet_edges()
        self.aliens.update()

    def _check_fleet_edges(self):
        """will change the direction when the fleet touches edge of screen"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """will move the fleet down and change the direction of its horizontal movement"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
            alien.y = float(alien.rect.y)

        self.settings.fleet_direction *= -1

    def check_bottom(self):
        """check if any aliens have reached the bottom of the screen"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                return True
        return False