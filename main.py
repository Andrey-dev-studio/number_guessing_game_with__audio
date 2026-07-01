import winsound
import random
import pygame
import time
import threading

def play_music(mp3file):
    pygame.mixer.init()
    pygame.mixer.music.load(mp3file)
    pygame.mixer.music.play()

def play_victory_music(mp3file):
    pygame.mixer.init()
    pygame.mixer.music.load(mp3file)
    pygame.mixer.music.play()

def stop_music():
        pygame.mixer.music.stop()

        pygame.mixer.quit()
        time.sleep(2)
        victory_music_thread.start()




music_thread = threading.Thread(target=play_music, args=("music.mp3",))
victory_music_thread = threading.Thread(target=play_music, args=("victory.mp3",))

music_thread.start()
#input_thread.start()

score = 0
finished_game = False
def guess(x, score):
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number:
        guess = int(input(f"Guess a number between 1 and {x}: "))
        score += 1
        if guess < random_number:
            print("Too low.")
        elif guess > random_number:
            print("Too high.")

    print("Congratulations! You guessed the number {} correctly. Your score is: {} ".format(random_number, score))

    stop_music()




guess(10, score)