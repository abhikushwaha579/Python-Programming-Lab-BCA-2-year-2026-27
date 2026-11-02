import time

def countdown_timer(seconds):
    while seconds > 0:
     
        mins, secs = divmod(seconds, 1)
        
       
        timer_format = f"{mins:02d}:{secs:02d}"
        
      
        print(timer_format, end="\r")
        
       
        time.sleep(1)
        seconds -= 1
        
    print("Time's up! ⏰")


countdown_timer(10)
