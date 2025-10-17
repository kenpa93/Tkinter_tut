# Import tkinter module
import tkinter as tk

# Create a root window
root = tk.Tk()
root.geometry("300x100")

# Create a label to display the timer
timer_label = tk.Label(root, text="00:00", font=("Arial", 32))
timer_label.pack()

# Create a variable to store the seconds
seconds = 0

# Define a function to update the timer
def update_timer():
    # Declare seconds as global variable
    global seconds

    # Increment seconds by one
    seconds += 1

    # Convert seconds to minutes and seconds format
    minutes = seconds // 60
    remainder = seconds % 60

    # Format the timer text with leading zeros
    timer_text = f"{minutes:02}:{remainder:02}"

    # Update the label text with the timer text
    timer_label.config(text=timer_text)

    # Call the function again after one second using root.after method
    root.after(1000, update_timer)

# Call the update_timer function for the first time
update_timer()

# Start the main loop of the root window
root.mainloop()

