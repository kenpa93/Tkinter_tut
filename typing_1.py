# Importing modules
import tkinter as tk
import random
import timeit

# Creating root window
root = tk.Tk()
root.title("Typing Test")
root.geometry("600x400")

# Creating variables
words = ["apple", "banana", "orange", "grape", "pear", "mango", "cherry", "peach"] # List of words
word = random.choice(words) # Random word
start_time = 0 # Start time
end_time = 0 # End time
wpm = 0 # Words per minute
accuracy = 0 # Accuracy

# Creating functions
def start(): # Function to start the test
    global word, start_time
    word_label.config(text=word) # Displaying random word on label
    entry.delete(0, tk.END) # Clearing entry box
    entry.focus() # Focusing on entry box
    start_time = timeit.default_timer() # Recording start time

def check(): # Function to check the result
    global word, end_time, wpm, accuracy 
    typed_word = entry.get() # Getting typed word from entry box 
    end_time = timeit.default_timer() # Recording end time 
    elapsed_time = end_time - start_time # Calculating elapsed time 
    wpm = round((len(word) / 5) / (elapsed_time / 60), 2) # Calculating words per minute 
    if typed_word == word: # Checking if typed word matches random word 
        accuracy = 100 
        result_label.config(text=f"Correct! Your WPM is {wpm} and your accuracy is {accuracy}%.", fg="green") 
        root.after(3000, start) # Starting a new test after 3 seconds 
    else: 
        accuracy = round((len(word) - len(set(typed_word)^set(word))) / len(word) * 100 ,2)
        result_label.config(text=f"Wrong! Your WPM is {wpm} and your accuracy is {accuracy}%.", fg="red") 

# Creating widgets

title_label = tk.Label(root, text="Typing Test", font=("Arial", 24)) 
title_label.pack(pady=20)

word_label = tk.Label(root, text="", font=("Arial", 18)) 
word_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 18)) 
entry.pack(pady=10)

check_button = tk.Button(root, text="Check", command=check) 
check_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 16)) 
result_label.pack(pady=10)

start() # Starting the test

root.mainloop() # Running main loop