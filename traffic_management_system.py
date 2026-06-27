import time
from datetime import datetime
def countdown(seconds):
    while seconds > 0:
        print(f"⏳ {seconds} second(s) remaining...")
        time.sleep(1)
        seconds -= 1
print("🚦 Smart Traffic Signal")
vechile_type=input("Enter the type of vechile:  ")
if vechile_type=='ambulance' or vechile_type=='police' or vechile_type=='firebrigade':
    print("🚑 Ambulance Detected")
    print("🟢 GREEN SIGNAL")
    countdown(10)
    print("🔴 RED SIGNAL")
    
else:
    emergency=input("It is any emergency: ")
    if emergency=="yes":
        print("🚨 Emergency Alert")
        print("🟢 GREEN SIGNAL")
        countdown(10)
        print("🔴 RED SIGNAL")
        
    else:
        hour = datetime.now().hour
        mint=datetime.now().minute
        if hour<16 and hour>=12:
                print("Low Traffic")
                print("🟢 GREEN SIGNAL")
                countdown(5)
                print("🟡 YELLOW SIGNAL")
                countdown(7)
                print("🔴 RED SIGNAL")
        elif (hour >=7 and hour<=9):
            if now.strftime("%p")=="AM":
                print("High Traffice")
                print("School student time")
                print("🔴 RED SIGNAL")
                countdown(8)
                print("🟢 GREEN SIGNAL")
        else:
            print("Moderate Traffice")
            print("🟡 YELLOW SIGNAL")
            countdown(5)
            print("🟢 GREEN SIGNAL")
            countdown(3)
            print("🔴 RED SIGNAL")
            
            
            
            
            
        
                
            
            
             