# Importing the modules
import tkinter as tk
import time

# Creating the main window
ws = tk.Tk()
ws.title("Countdown Timer")
ws.geometry("500x400")
ws.resizable(0, 0)

# Creating the widgets
hour = tk.StringVar()
minute = tk.StringVar()
second = tk.StringVar()

hour.set("00")
minute.set("00")
second.set("00")

hour_entry = tk.Entry(ws, width=3, font=("Arial", 18, ""), textvariable=hour)
hour_entry.place(x=80, y=20)

minute_entry = tk.Entry(ws, width=3, font=("Arial", 18, ""), textvariable=minute)
minute_entry.place(x=130, y=20)

second_entry = tk.Entry(ws, width=3, font=("Arial", 18, ""), textvariable=second)
second_entry.place(x=180, y=20)

label = tk.Label(ws, font=("Arial", 18, ""), text="Enter the time in HH:MM:SS format")
label.place(x=20, y=80)

def startCountdown():
    # Getting the user input
    try:
        hh = int(hour.get())
        mm = int(minute.get())
        ss = int(second.get())
        # Converting the time to seconds
        total_seconds = hh * 3600 + mm * 60 + ss
        # Updating the label with the time left
        while total_seconds > -1:
            # Dividing the seconds into hours, minutes and seconds
            mins, secs = divmod(total_seconds, 60)
            hours = mins // 60
            # Formatting the time
            timer = "{:02d}:{:02d}:{:02d}".format(hours, mins, secs)
            # Displaying the timer
            label.config(text=timer)
            # Updating the GUI
            ws.update()
            # Waiting for one second
            time.sleep(1)
            # Decreasing the seconds by one
            total_seconds -= 1
        # Displaying the message when the time is up
        label.config(text="Time is up!")
    except:
        # Displaying the error message when the input is invalid
        label.config(text="Please enter a valid time")

# Creating the start button
start_btn = tk.Button(ws, text="START", bd=5, command=startCountdown)
start_btn.place(x=120, y=120)

# Running the main loop
ws.mainloop()