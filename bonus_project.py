import time

def start_timer():
    user_input = input("greq jamanaky (h:m:s): ")
    
    h, m, s = map(int, user_input.split(':'))
    
    total_seconds = h * 3600 + m * 60 + s

    while total_seconds >= 0:

        hrs = total_seconds // 3600
        mins = (total_seconds % 3600) // 60
        secs = total_seconds % 60
        
        timer_display = "{:02d}:{:02d}:{:02d}".format(hrs, mins, secs)
        
        print(timer_display)
        
        time.sleep(1)
        
        total_seconds -= 1

    print("jamanki avart!")

if __name__ == "__main__":
    start_timer()