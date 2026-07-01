import random
import pygame
import time
import threading


def play_music(mp3file):
    pygame.mixer.init()
    pygame.mixer.music.load(mp3file)
    pygame.mixer.music.play(-1)  # Loop the background music


def play_victory_music(mp3file):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(mp3file)
    pygame.mixer.music.play()

    # Wait until the victory music finishes
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.quit()


music_thread = threading.Thread(
    target=play_music,
    args=("music.mp3",),
    daemon=True
)

music_thread.start()

score = 0


def guess(x, score):
    random_number = random.randint(1, x)
    player_guess = 0

    while player_guess != random_number:
        player_guess = int(input(f"Guess a number between 1 and {x}: "))
        score += 1

        if player_guess < random_number:
            print("Too low.")
        elif player_guess > random_number:
            print("Too high.")

    print(
        f"Congratulations! You guessed the number {random_number} correctly. "
        f"Your score is: {score}"
    )

    play_victory_music("victory.mp3")


guess(10, score)