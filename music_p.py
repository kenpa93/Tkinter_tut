# Import tkinter and pygame modules
import tkinter as tk
import pygame

# Create a root window
root = tk.Tk()
root.title("Music Player")

# Initialize pygame mixer
pygame.mixer.init()

# Define a function to load a music file
def load():
    # Get the file name from the entry widget
    #filename = entry.get()
    # Load the music file using pygame mixer
    pygame.mixer.music.load("love.mp3")

# Define a function to play the music file
def play():
    # Play the music file using pygame mixer
    pygame.mixer.music.play()

# Define a function to pause the music file
def pause():
    # Pause the music file using pygame mixer
    pygame.mixer.music.pause()

# Define a function to resume the music file
def resume():
    # Resume the music file using pygame mixer
    pygame.mixer.music.unpause()

# Define a function to stop the music file
def stop():
    # Stop the music file using pygame mixer
    pygame.mixer.music.stop()

# Create an entry widget to enter the file name
entry = tk.Entry(root)
entry.pack()

# Create a button widget to load the music file
load_button = tk.Button(root, text="Load", command=load)
load_button.pack()

# Create a button widget to play the music file
play_button = tk.Button(root, text="Play", command=play)
play_button.pack()

# Create a button widget to pause the music file
pause_button = tk.Button(root, text="Pause", command=pause)
pause_button.pack()

# Create a button widget to resume the music file
resume_button = tk.Button(root, text="Resume", command=resume)
resume_button.pack()

# Create a button widget to stop the music file
stop_button = tk.Button(root, text="Stop", command=stop)
stop_button.pack()

# Start the main loop of tkinter
root.mainloop()