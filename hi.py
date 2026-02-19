import winsound
import time

def beep_alarm():
    for _ in range(5):
        winsound.Beep(4000, 500)
        winsound.Beep(6000, 300)


total_seconds = int(input("Enter countdown time in seconds: "))

while total_seconds > 0:
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")
    time.sleep(2)
    total_seconds -= 1
    print("TIME UP!")

    beep_alarm()
 


   
