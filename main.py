import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
import sys
from shot import Shot
from constants import ASTEROID_MIN_RADIUS
def main():
    print("Starting Asteroids with pygame version: pygame 2.6.1")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    pygame.init()
    try:
        pygame.mixer.init()
        explosion_sound = pygame.mixer.Sound("explosion.wav")
    except pygame.error:
        explosion_sound = None
    try:
        pygame.mixer.init()
        background_sound = pygame.mixer.Sound("background_sound.wav")
    except pygame.error:
        background_sound = None
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    AsteroidField.containers = updatable
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    player = Player(x, y)
    asteroidfield = AsteroidField()
    score = 0
    game_over = False
    font = pygame.font.SysFont(None, 80)
    text = font.render(f"GAME OVER", True, "red")
    elapsed_time = 0
    background = pygame.image.load("background.png")
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        dt = clock.tick(60) / 1000
        elapsed_time += dt
        speed_multiplier = 1 + (elapsed_time * 0.05)
        if background_sound:
            background_sound.play(loops=-1)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            asteroid.velocity = asteroid.velocity.normalize() * (asteroid.radius * speed_multiplier)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                player.kill()
                game_over = True
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    if explosion_sound:
                        explosion_sound.play()
                    asteroid.split()
                    score += int(100 * (ASTEROID_MIN_RADIUS / asteroid.radius))
                    shot.kill()
        screen.blit(background, (0, 0))
        if game_over:
            font = pygame.font.SysFont(None, 80)
            text = font.render(f"GAME OVER", True, "red")
            screen.blit(text, (470, 300))
        font = pygame.font.SysFont(None, 36)
        text = font.render(f"Score: {score}", True, "white")
        screen.blit(text, (10, 10))
        font = pygame.font.SysFont(None, 36)
        text = font.render(f"Asteroids Clone", True, "yellow")
        screen.blit(text, (550, 15))
        for drawables in drawable:
            drawables.draw(screen)
        pygame.display.flip()
        
        
        
        
            


if __name__ == "__main__":
    main()
