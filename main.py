from pynput import keyboard
import pygame
import string
# Инициализируем pygame mixer
pygame.mixer.init()

# Загружаем звуки
sound_normal = pygame.mixer.Sound("button.wav")
sound_enter = pygame.mixer.Sound("enter.wav")
sound_space = pygame.mixer.Sound("space.mp3")
sound_backspace = pygame.mixer.Sound("backspace.mp3")
# sound_strong = pygame.mixer.Sound("sthm.mp3")

def on_press(key):
    try:
        if hasattr(key, 'char') and key.char is not None:
            if key.char.islower():
                sound_normal.play()
            elif key.char.isupper():
                sound_enter.play()
        elif key == keyboard.Key.enter:
            sound_enter.play()
        elif key == keyboard.Key.space:
            sound_space.play()
        elif key == keyboard.Key.backspace:
            sound_backspace.play()
    except Exception as e:
        print("Ошибка:", e)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
