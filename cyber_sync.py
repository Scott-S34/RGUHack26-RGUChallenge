import sys
import os
import socket
import time
import random
import subprocess
from sense_hat import SenseHat

matrix_led = SenseHat()

#the network setup
Headless_PI = ["192.168.4.3", "192.168.4.4", "192.168.4.5"]
USER = "pi"
PORT = 5005
#PORT= 4096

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

# ---LED DISPLAYS---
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
    matrix_led.show_message("These aren't the droids you're looking for", scroll_speed=0.07, text_colour=STAR_WHITE, back_colour=BLACK)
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
    
# Monitor PI SHouts at the other PIs to wake up
def run_as_performer():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADOR, 1)
        s.blind(('0.0.0.0', PORT))
        s.listen()
        
        conn, addr = s.accept()
        with conn:
            data = conn.recv(1024).decode()
            if data == "START":
                while True:
                    play_all()
                    

# PART 2:
def run_as_conductor():
    #play_all()
    #1 get name of this file
    my_filename = os.path.basename(__file__)
    my_filepath = os.path.abspath(__file__)
    
    print("Deploying to other Pi....")
    for ip in Headless_PI:
        #2 Copy this file to the other PIs silently
        #PASSWORD = USER
        scp_cmd = ["scp", my_filepath, f"{USER}@{ip}:/home/{USER}/{my_filename}"]
        print(my_filepath)
        #scp_cmd = ["sshpass","-p",PASSWORD,"scp","-o","StrictHostKeyChecking=no",my_filepath, f"{USER}@{ip}:/home/{USER}/{my_filename}"]
        subprocess.run(scp_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        
        #3 Use SSH to run this file on the other PI passing the word
        remote_cmd = f"nohup /usr/bin/python3 /home/{USER}/{my_filename} performer > /home/{USER}/performer.log 2>&1 &"
        #/dev/null 2>&1 &"
        ssh_cmd = ["ssh", f"{USER}@{ip}", remote_cmd]
        subprocess.Popen(ssh_cmd)
        subprocess.run(["ssh",ip," python3 /home/pi/RGUHack26/cyber_sync.py"])
        print(f"Deployed and launched on {ip}")
        
    print("Waiting 5 seconds for them to wake up...")
    for ip in Headless_PI:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(1)
                s.connect((ip, PORT))
                s.sendall(b"START")
        except Exception:
            pass
        
    print("Starting main show...")
    while True:
        play_all()
        
#--ignition
if __name__ == "__main__":
    try:
        matrix_led.clear()
        # If we passed the word "performer" in the terminal command, act as listener
        if len(sys.argv) > 1 and sys.argv[1] == "performer":
                run_as_performer()
        else:
                run_as_conductor()
    except KeyboardInterrupt:
        matrix_led.clear()
    except Exception:
        matrix_led.clear()
        
    
    
            