"""
2D Car Dodge Game
A beginner-friendly top-down driving game made with Python and Pygame.

Run:
    python -m pip install -r requirements.txt
    python car_game.py
"""

import json
import random
import sys
from pathlib import Path

import pygame





# ----------------------------- SETTINGS ------------------------------------

WIDTH = 600
HEIGHT = 750
FPS = 60

ROAD_LEFT = 90
ROAD_RIGHT = WIDTH - 90
ROAD_WIDTH = ROAD_RIGHT - ROAD_LEFT

LANES = 3
LANE_WIDTH = ROAD_WIDTH // LANES
PLAYER_WIDTH = 48
PLAYER_HEIGHT = 86
ENEMY_WIDTH = 48
ENEMY_HEIGHT = 86

START_SPEED = 5.0
MAX_SPEED = 13.0
SPEED_INCREASE = 0.0008
ENEMY_SPAWN_MS = 950

WHITE = (245, 245, 245)
BLACK = (20, 20, 24)
DARK_GREY = (48, 50, 55)
ROAD_GREY = (65, 68, 73)
GREEN = (35, 145, 75)
YELLOW = (250, 210, 65)
RED = (220, 55, 55)
BLUE = (55, 130, 225)
ORANGE = (235, 135, 45)

SAVE_FILE = Path(__file__).with_name("highscore.json")


# ----------------------------- INITIAL SETUP -------------------------------

pygame.init()
pygame.display.set_caption("2D Car Dodge")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

FONT = pygame.font.SysFont("arial", 25)
SMALL_FONT = pygame.font.SysFont("arial", 18)
BIG_FONT = pygame.font.SysFont("arial", 48, bold=True)


# ----------------------------- HELPER FUNCTIONS ----------------------------

def load_high_score():
    """Read the saved high score. Return zero if no save exists yet."""
    try:
        data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        return max(0, int(data.get("high_score", 0)))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return 0


def save_high_score(score):
    """Save the high score in a small JSON file beside this Python file."""
    try:
        SAVE_FILE.write_text(
            json.dumps({"high_score": int(score)}, indent=4),
            encoding="utf-8",
        )
    except OSError:
        # The game can still run if the folder is read-only.
        pass


def draw_text(surface, text, font, color, center):
    """Draw text so that its center is at the supplied (x, y) position."""
    image = font.render(str(text), True, color)
    rect = image.get_rect(center=center)
    surface.blit(image, rect)


def lane_center(lane_index):
    """Return the horizontal center of a lane."""
    return ROAD_LEFT + lane_index * LANE_WIDTH + LANE_WIDTH // 2


def make_car_surface(color, width, height, player=False):
    """Create a simple car image using Pygame shapes (no image files needed)."""
    car = pygame.Surface((width, height), pygame.SRCALPHA)

    # Main body and cabin.
    pygame.draw.rect(car, color, (5, 5, width - 10, height - 10), border_radius=10)
    pygame.draw.rect(
        car, (35, 45, 58), (11, 18, width - 22, 25), border_radius=6
    )
    pygame.draw.rect(
        car, (35, 45, 58), (11, height - 42, width - 22, 23), border_radius=6
    )

    # Front lights and rear lights.
    light_color = YELLOW if player else (255, 90, 75)
    pygame.draw.rect(car, light_color, (8, 7, 9, 5), border_radius=2)
    pygame.draw.rect(car, light_color, (width - 17, 7, 9, 5), border_radius=2)
    pygame.draw.rect(car, RED, (8, height - 12, 9, 5), border_radius=2)
    pygame.draw.rect(car, RED, (width - 17, height - 12, 9, 5), border_radius=2)

    # Small side mirrors.
    pygame.draw.rect(car, BLACK, (1, 28, 6, 13), border_radius=2)
    pygame.draw.rect(car, BLACK, (width - 7, 28, 6, 13), border_radius=2)

    return car


def draw_road(surface, road_offset):
    """Draw the grass, road edges, road surface and moving lane markings."""
    surface.fill(GREEN)

    pygame.draw.rect(
        surface, ROAD_GREY,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )
    pygame.draw.rect(surface, WHITE, (ROAD_LEFT, 0, 5, HEIGHT))
    pygame.draw.rect(surface, WHITE, (ROAD_RIGHT - 5, 0, 5, HEIGHT))

    # Dashed lane dividers scroll downward to create a moving-road effect.
    dash_height = 48
    gap = 34
    for divider in range(1, LANES):
        x = ROAD_LEFT + divider * LANE_WIDTH - 2
        y = -dash_height + int(road_offset) % (dash_height + gap)
        while y < HEIGHT:
            pygame.draw.rect(surface, YELLOW, (x, y, 4, dash_height))
            y += dash_height + gap


# ----------------------------- GAME OBJECTS --------------------------------

class TrafficCar:
    """An enemy car that travels down the road."""

    COLORS = [RED, BLUE, ORANGE, (145, 85, 190), (235, 235, 235)]

    def __init__(self, lane, y=-ENEMY_HEIGHT):
        self.lane = lane
        self.x = lane_center(lane) - ENEMY_WIDTH // 2
        self.y = float(y)
        self.image = make_car_surface(
            random.choice(self.COLORS), ENEMY_WIDTH, ENEMY_HEIGHT
        )
        self.rect = self.image.get_rect(topleft=(self.x, int(self.y)))

    def update(self, speed):
        self.y += speed
        self.rect.y = int(self.y)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class CarGame:
    """Controls the game state, player, traffic, score and drawing."""

    def __init__(self):
        self.high_score = load_high_score()
        self.player_image = make_car_surface(
            BLUE, PLAYER_WIDTH, PLAYER_HEIGHT, player=True
        )
        self.reset()
        self.state = "menu"

    def reset(self):
        """Start a fresh run and reset all run-specific values."""
        self.player_lane = 1
        self.player_y = HEIGHT - PLAYER_HEIGHT - 35
        self.player_rect = self.player_image.get_rect(
            midbottom=(lane_center(self.player_lane), self.player_y + PLAYER_HEIGHT)
        )
        self.traffic = []
        self.score = 0
        self.speed = START_SPEED
        self.road_offset = 0.0
        self.last_spawn = pygame.time.get_ticks()
        self.state = "playing"

    def move_player(self, direction):
        """Move one lane left (-1) or right (+1), without leaving the road."""
        self.player_lane = max(0, min(LANES - 1, self.player_lane + direction))
        self.player_rect.centerx = lane_center(self.player_lane)

    def spawn_traffic(self):
        """Spawn a traffic car in a lane that is not already blocked near top."""
        available_lanes = []
        for lane in range(LANES):
            lane_is_clear = all(
                car.lane != lane or car.y > 180
                for car in self.traffic
            )
            if lane_is_clear:
                available_lanes.append(lane)

        if available_lanes:
            lane = random.choice(available_lanes)
            self.traffic.append(TrafficCar(lane))

    def update(self):
        """Update positions, score, speed, spawning and collision checks."""
        if self.state != "playing":
            return

        self.speed = min(MAX_SPEED, START_SPEED + self.score * SPEED_INCREASE)
        self.road_offset += self.speed

        now = pygame.time.get_ticks()
        # Spawn traffic a little more frequently as the player progresses.
        spawn_delay = max(430, ENEMY_SPAWN_MS - self.score * 2)
        if now - self.last_spawn >= spawn_delay:
            self.spawn_traffic()
            self.last_spawn = now

        for car in self.traffic:
            car.update(self.speed)

        # Remove cars after they have completely passed the screen.
        passed_cars = [car for car in self.traffic if car.y > HEIGHT]
        self.traffic = [car for car in self.traffic if car.y <= HEIGHT]
        self.score += len(passed_cars)

        # A collision ends the current run.
        for car in self.traffic:
            if self.player_rect.colliderect(car.rect):
                self.state = "game_over"
                if self.score > self.high_score:
                    self.high_score = self.score
                    save_high_score(self.high_score)
                break

    def draw_hud(self):
        """Draw the current score and best score."""
        pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, 48))
        score_image = FONT.render(f"Score: {self.score}", True, WHITE)
        best_image = SMALL_FONT.render(
            f"Best: {self.high_score}", True, WHITE
        )
        screen.blit(score_image, (16, 9))
        screen.blit(best_image, (WIDTH - best_image.get_width() - 16, 14))

    def draw(self):
        """Draw the complete current frame."""
        draw_road(screen, self.road_offset)

        for car in self.traffic:
            car.draw(screen)

        screen.blit(self.player_image, self.player_rect)
        self.draw_hud()

        if self.state == "menu":
            self.draw_overlay(
                "2D CAR DODGE",
                ["Avoid the traffic and survive!", "Press ENTER to start",
                 "Move with LEFT / RIGHT or A / D", "Press ESC to quit"],
            )
        elif self.state == "paused":
            self.draw_overlay("PAUSED", ["Press P to continue", "Press ESC to quit"])
        elif self.state == "game_over":
            self.draw_overlay(
                "GAME OVER",
                [f"Your score: {self.score}",
                 f"Best score: {self.high_score}",
                 "Press ENTER to play again", "Press ESC to quit"],
            )

        pygame.display.flip()

    def draw_overlay(self, title, lines):
        """Draw a dark transparent panel with a title and instruction lines."""
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 145))
        screen.blit(overlay, (0, 0))

        panel = pygame.Rect(55, 235, WIDTH - 110, 285)
        pygame.draw.rect(screen, (25, 27, 32), panel, border_radius=18)
        pygame.draw.rect(screen, WHITE, panel, width=2, border_radius=18)

        draw_text(screen, title, BIG_FONT, YELLOW, (WIDTH // 2, 290))

        for index, line in enumerate(lines):
            draw_text(
                screen, line, FONT, WHITE,
                (WIDTH // 2, 355 + index * 38)
            )


# ----------------------------- MAIN LOOP -----------------------------------

def main():
    """Run the game until the player closes the window."""
    game = CarGame()
    running = True

    while running:
        # Limit the game to the selected frames per second.
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif game.state == "menu" and event.key in (
                    pygame.K_RETURN, pygame.K_KP_ENTER
                ):
                    game.reset()

                elif game.state == "game_over" and event.key in (
                    pygame.K_RETURN, pygame.K_KP_ENTER
                ):
                    game.reset()

                elif game.state == "playing":
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        game.move_player(-1)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        game.move_player(1)
                    elif event.key == pygame.K_p:
                        game.state = "paused"

                elif game.state == "paused" and event.key == pygame.K_p:
                    game.state = "playing"

        # Holding the arrow keys also moves the car one lane at a time.
        # Movement is event-based above to prevent the car sliding off-road.
        game.update()
        game.draw()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
