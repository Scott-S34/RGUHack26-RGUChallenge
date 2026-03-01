import sys
import os
import socket
import time
import random
import subprocess
from sense_hat import SenseHat

matrix_led = SenseHat()

YELLOW = (255, 255, 0)
CYBER_BLUE = (0,0,50)
ARES_RED = (255, 0, 0)
STAR_WHITE = (255, 255, 255)
UNITY_PINK = (255, 20, 147)
UNITY_PURPLE = (128, 0, 128)
WHITE = (255,255,255)
BLACK = (0,0,0)
P = UNITY_PURPLE
W = WHITE

rgu_pixels = [
    P,P,P,P,P,P,P,P,
    P,W,W,P,W,W,P,W,
    P,W,P,W,W,P,P,W,
    P,W,W,P,W,P,W,W,
    P,W,P,W,W,P,P,W,
    P,W,P,W,W,W,P,W,
    P,P,P,P,P,P,P,P,
    P,P,P,P,P,P,P,P
    ]


def play_all():
    #Cyberpunk
    for _ in range(2):
        if random.random() < 0.2:
            matrix_led.show_message("CYBERPUNK", scroll_speed=0.04, text_colour=CYBER_BLUE, back_colour=YELLOW)
        else:
            matrix_led.show_message("CYBERPUNK", scroll_speed=0.08, text_colour=YELLOW, back_colour=CYBER_BLUE)
    time.sleep(0.5)
    
    #RGU
    matrix_led.set_pixels(rgu_pixels)
    time.sleep(2)
    matrix_led.clear()
    time.sleep(0.5)
    
    # TRON
    matrix_led.show_message("TRON ARES", scroll_speed=0.1, text_colour=ARES_RED, back_colour=BLACK)
    time.sleep(0.5)
    
    #Star Wars
    matrix_led.show_message("These aren't the PIs you're looking for", scroll_speed=0.07, text_colour=STAR_WHITE, back_colour=BLACK)
    time.sleep(0.5)
    
    # Visualiser THEFATRAT
    for _ in range(40):
        pixels = [BLACK] * 64
        for col in range(8):
            height = random.randint(1,8)
            for row in range(8 - height, 8):
                index = (row*8) + col
                pixels[index] = UNITY_PURPLE if row > 3 else UNITY_PINK
        matrix_led.set_pixels(pixels)
        time.sleep(0.1)
    matrix_led.clear()
    time.sleep(1)
    
play_all()
