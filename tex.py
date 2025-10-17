# Define the file path and name
file_path = "my_text_file.txt"

# Open the file in write mode
with open(file_path, "w") as f:
    # Write some text to the file
    f.write("Hello world!\n")
    f.write("This is a text file created by Python.\n")

# Close the file
f.close()