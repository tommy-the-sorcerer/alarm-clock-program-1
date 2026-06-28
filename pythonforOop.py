
import datetime
import time
import pygame
def set_alarm(alarm_time):
    print(f"alarm set for {alarm_time} successfully.")
    sound_file="rendu-kallu.mp3"
    is_running=True
    while is_running:
        curr_time=datetime.datetime.now().strftime("%H:%M:%S")
        print(curr_time)
        if curr_time==alarm_time:
            print("Wakey......Wakey.......TIME FOR SCHOOOL !")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            is_running=False
        time.sleep(1)

if __name__=="__main__":
    alarm_time=input("enter the alarm time(HH:MM:SS) :")
    set_alarm(alarm_time)


