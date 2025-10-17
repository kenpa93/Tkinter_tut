# Import the required modules
import fpdf # For creating PDF files
import sys # For accessing command-line arguments

# Check if the user has provided a text file name as an argument
if len(sys.argv) < 2:
    print("Usage: python text_to_pdf.py filename.txt")
    sys.exit(1)

# Get the text file name from the argument
text_file = sys.argv[1]

# Create a PDF object
pdf = fpdf.FPDF()

# Add a page to the PDF
pdf.add_page()

# Set the font and size for the PDF
pdf.set_font("Arial", size=12)

# Open the text file in read mode
with open(text_file, "r") as f:
    # Loop through each line in the text file
    for line in f:
        # Write the line to the PDF
        pdf.write(5, line)

# Save the PDF file with the same name as the text file
pdf_file = text_file.replace(".txt", ".pdf")
pdf.output(pdf_file)

# Print a success message
print(f"Successfully converted {text_file} to {pdf_file}")