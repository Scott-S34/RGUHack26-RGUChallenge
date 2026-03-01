from sense_hat import SenseHat
import random
import time

matrix_led = SenseHat()


x = 0
y = 7

yellow = [128,128,0]
green = [0,255,0]
purple = [255,0,255]
red = [255,0,0]


#matrix_led.set_pixel(x,y,yellow)
#matrix_led.set_pixel(y,x,green)
#matrix_led.set_pixel(x,x,purple)


#while True:
    #x = random.randint(0,7)
    #y = random.randint(0,7)
    #matrix_led.set_pixel(x,y,red)
    #time.sleep(0.05)


while True:
    matrix_led.show_message("These aren't the droids you are looking for", text_colour=red)
