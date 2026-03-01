from sense_hat import SenseHat
import random
import time

matrix_led = SenseHat()

YELLOW = (255,255,0)
BLUE = (0,0,50)
BLACK = (0,0,0)

def display_cyberpunk():
    #balance brigheness
    matrix_led.low_light = False
    
    msg = "CYBERPUNK"
    
    try:
        while True:
            matrix_led.show_message(
                msg,
                scroll_speed=0.1,
                text_colour=YELLOW,
                back_colour=BLUE
            )
            
            time.sleep(0.5)
    
    except KeyboardInterrupt:
        matrix_led.clear()
        

display_cyberpunk()