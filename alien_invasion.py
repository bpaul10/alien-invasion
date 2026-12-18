"""
program name: ultra alien invasion
Author: Bernard Paul 
Purpose: this is the main alien invasion file that runs the main game 
starter link:
date updated: 12/18/26

"""
import sys
from time import sleep
import pygame 
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard

from ship import Ship
from bullet import Bullet
from alien import Alien
from arsenal import Vault
from alien_fleet import AlienFleet

from button import Button
from hud import HUD
class AlienInvasion:
    """Overall class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game, cand create game resources"""
        pygame.init()

        self.clock = pygame.time.Clock() #creates the game clock which controls frame rate
        self.settings = Settings() #loads the game settings
        self.font = pygame.font.SysFont(None, 36) #making the font for the displaying health and ability info 
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) #creates the game window in full screen
        #screen dimensions of the game based off the actual screen
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        #displays the game name 
        pygame.display.set_caption("Ultra Alien Invasion -Track 1 Mechnics")
        self.font = pygame.font.SysFont(None, 72)

        # Create an instance to store game statistics.
        self.stats = GameStats(self)
        #self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.vault = Vault(self) #vault manages the players bullets 
        self.score = 0
        self.level = 1
        
        self.bullets = pygame.sprite.Group() #makes the group that stores the bullets
        # Create and manage the enemy fleet.
        self.fleet = AlienFleet(self)

        #start Alien Invasion in an active state
        self.game_active = True
        #self.play_button = Button(self, "Play")  
        self.game_over = False
        
        self.play_button = Button(self, "Play")
        self.hud = HUD(self)

        pygame.mouse.set_visible(True)
    def run_game(self):
        """Start the main game loop."""

        while True:
            self._check_events()

            if self.game_active and not self.game_over:
                self.ship.update()
                self.fleet.update()
                self.vault.update()

                self._check_bullet_alien_collisions()
                self._check_ship_alien_collisions()
                self._check_aliens_bottom()
             
            self._update_screen()
            self.clock.tick(60)
    def _check_bullet_alien_collisions(self):
        """Remove aliens when bullets hit them and update the score."""

        collisions = pygame.sprite.groupcollide(
            self.vault.bullets,
            self.fleet.aliens,
            True,
            True
        )

        # Add points for every alien destroyed.
        if collisions:
            for aliens in collisions.values():
                self.score += (
                    len(aliens) * self.settings.alien_points
                )

            print(f"CURRENT SCORE: {self.score}")

        # Create a new fleet when all aliens are destroyed.
        if not self.fleet.aliens:
            self.level += 1
            self.settings.increase_speed()
            self.fleet.create_fleet()
    def _check_ship_alien_collisions(self):
        """check if an alien collides with the player's ship."""

        collisions = pygame.sprite.spritecollide(
            self.ship,
            self.fleet.aliens,
            False
        )

        if collisions:
            print("SHIP COLLISION DETECTED!")

            for alien in collisions:
                alien.kill()

                if not self.ship.shield_active:
                    self.ship.take_damage()

                print("CURRENT HEALTH:", self.ship.health)

                if self.ship.health <= 0:
                    print("PLAYER DIED!")
                    self.game_over = True
                    return
    def _check_aliens_bottom(self):
        """will end the game when an alien reaches the bottom."""

        if self.fleet.check_bottom():
            self.game_over = True
    def _check_events(self):
        """Check for keyboard, mouse, and quit events."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:
                    mouse_position = event.pos

                    # Check if Play or Restart was clicked.
                    if self.play_button.rect.collidepoint(mouse_position):

                        if not self.game_active or self.game_over:

                            if self.game_over:
                                self._restart_game()
                            else:
                                self._start_game()

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        if not self.game_active or self.game_over:
            return
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
            pygame.quit()

        elif event.key == pygame.K_SPACE:
            if not self.game_over:
                self.vault.fire()

        elif event.key == pygame.K_s:
            if not self.game_over:
                self.ship.activate_shield()

        elif event.key == pygame.K_t:
            if not self.game_over:
                self.ship.activate_triple_shot()

        elif event.key == pygame.K_r:
            print("R KEY PRESSED")

            if self.game_over:
                print("RESTARTING GAME...")
                self._restart_game()
                print("GAME OVER STATUS:", self.game_over)
                print("GAME ACTIVE STATUS:", self.game_active)

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        pygame.mouse.set_visible(False)
  
   
 
  
    def _create_fleet(self):
        """create the fleet of aliens"""
        #create an alien and keep doing until there is no room
        #spacing between aliens is one alient width and one alien hieght 

        # make an alien
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):

            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

                #finished a rowl reset x value, and incremented y value 
            current_x = alien_width
            current_y += 2 * alien_height
    def _create_alien(self): #might have to add back in x_position, y_position
        """Create an alien and place it in the fleet"""
        new_alien = Alien(self)
        """     
        probably wont need this part of code anymore but keeping in case 
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        
        """
        self.aliens.add(new_alien)

    def _update_aliens(self):
        """check if the fleet is at an edge then update positions"""
        if self.game_over or not self.game_active:
            return

        self._check_fleet_edges()
        self.aliens.update()

        for alien in self.aliens.sprites():
            if alien.rect.colliderect(self.ship.rect):

                if self.ship.shield_active:
                    alien.reset_position()

                elif self.ship.take_damage():
                    alien.reset_position()

                    if self.ship.health <= 0:
                        self.game_over = True

            elif alien.rect.top >= self.settings.screen_height:
                alien.reset_position()
            


    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break


    def _change_fleet_direction(self):
        """drop the entire fleet and change the fleets direction"""

        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _ship_hit(self):
        """respond to the ship being hit by an alien"""
        if self.stats.ships_left > 0:

            #decrement ships_left, and update scoreboard
            self.stats.ships_left -=1
            #self.sb.prep_ships()
            #get rid of any remaining bullets and aliens
            self.bullets.empty()
            self.aliens.empty()

            #create a new fleet and center the ship
            self.create_fleet()
            self.ship.center_ship()
            #creates a pause
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _start_game(self):
        """Start the game for the first time."""
        self.game_active = True
        self.game_over = False

        pygame.mouse.set_visible(False)
    def _end_game(self):
        """Stop gameplay and show the game-over screen."""

        self.game_active = False
        self.game_over = True

        self.play_button.set_message("Restart")

        # Show the mouse cursor.
        pygame.mouse.set_visible(True)

        print("GAME OVER - MOUSE VISIBLE:", pygame.mouse.get_visible())


    def _restart_game(self):
        """Reset the game so the player can play again."""
        # Reset player health and position.
        self.ship.health = self.settings.ship_health
        self.ship.center_ship()

        # Reset movement.
        self.ship.moving_right = False
        self.ship.moving_left = False

        # Reset shield ability.
        self.ship.shield_active = False
        self.ship.shield_end_time = 0
        self.ship.shield_ready_time = 0

        # Reset triple-shot ability.
        self.ship.triple_shot_active = False
        self.ship.triple_shot_end_time = 0
        self.ship.triple_shot_ready_time = 0

        # Reset damage cooldown.
        self.ship.last_damage_time = 0

        # Remove existing bullets.
        self.vault.bullets.empty()
        self.vault.time_last_shot = 0

        # Reset game settings.
        self.settings.initialize_dynamic_settings()

        # Create a fresh alien fleet.
        self.fleet.create_fleet()

        # Reset score and level.
        self.score = 0
        self.level = 1

        # Reset game states.
        self.game_over = False
        self.game_active = True

        self.play_button.set_message("Play")

        pygame.mouse.set_visible(False)

    def _draw_start_screen(self):
        """Display the title and Play button."""
        title = self.font.render(
            "ULTRA ALIEN INVASION",
            True,
            (255, 255, 255)
        )

        title_rect = title.get_rect(
            center=(
                self.screen.get_width() // 2,
                self.screen.get_height() // 2 - 120
            )
        )

        self.screen.blit(title, title_rect)

        instructions = pygame.font.SysFont(
            None, 32
        ).render(
            "Press Q to quit",
            True,
            (200, 200, 200)
        )

        instructions_rect = instructions.get_rect(
            center=(
                self.screen.get_width() // 2,
                self.screen.get_height() // 2 + 90
            )
        )

        self.screen.blit(instructions, instructions_rect)

        self.play_button.draw_button()
    def _draw_game_over_screen(self):
        """Display the game-over message and restart button."""

        game_over_text = self.font.render(
            "GAME OVER",
            True,
            (255, 50, 50)
        )

        game_over_rect = game_over_text.get_rect(
            center=(
                self.screen.get_width() // 2,
                self.screen.get_height() // 2 - 120
            )
        )

        self.screen.blit(game_over_text, game_over_rect)

        self.play_button.draw_button()
    def _draw_health_bar(self):
        """drawing the players health bar"""
        bar_x =20
        bar_y = 20
        bar_width = 200
        bar_height = 25
        pygame.draw.rect(self.screen, (100, 100, 100), (bar_x, bar_y, bar_width, bar_height))

        health_width = int(bar_width * (self.ship.health / self.settings.ship_health))

        if self.ship.health > 50:
            health_color = (0, 200, 0)
        elif self.ship.health > 25:
            health_color = (255, 165, 0)
        else:
            health_color = (255, 0, 0)

        pygame.draw.rect(self.screen, health_color, (bar_x, bar_y, health_width, bar_height))


        health_text = self.font.render(f"Health: {self.ship.health}", True, (255, 255, 255))
        self.screen.blit(health_text, (20,55))

    def _draw_ability_status(self):
        """display if the shield and triple shot ability are active"""
        shield_status = ("ACTIVE" if self.ship.shield_active else "INACTIVE")

        triple_shot_status = ("ACTIVE" if self.ship.triple_shot_active else "INACTIVE")
        shield_text = self.font.render(f"Shield (S): {shield_status}", True, self.settings.shield_color)
        triple_shot_text = self.font.render(f"Triple Shot (T): {triple_shot_status}", True, (150, 0,150))

        self.screen.blit(shield_text, (20, 90))
        self.screen.blit(triple_shot_text, (20, 120))
    def _update_screen(self):
        """Draw all game objects and update the display."""

        self.screen.fill(self.settings.bg_color)

        if self.game_active and not self.game_over:

            # Hide cursor during gameplay.
            pygame.mouse.set_visible(False)

            self.fleet.aliens.draw(self.screen)
            self.ship.blitme()
            self.vault.draw()
            self.hud.draw()

        elif self.game_over:

            # Show cursor on game-over screen.
            pygame.mouse.set_visible(True)

            self._draw_game_over_screen()

        else:

            # Show cursor on start screen.
            pygame.mouse.set_visible(True)

            self._draw_start_screen()

        pygame.display.flip()
    
if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()