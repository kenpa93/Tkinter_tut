# Importing PyQt modules
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton
from PyQt5.QtWebEngineWidgets import QWebEngineView

# Creating an application object
app = QApplication([])

# Creating a window object
window = QWidget()

# Creating a layout object
layout = QVBoxLayout()

# Creating a line edit widget for entering URL
url_input = QLineEdit()

# Creating a button widget for loading URL
load_button = QPushButton("Load")

# Creating a web view widget for displaying web page
web_view = QWebEngineView()

# Adding widgets to layout
layout.addWidget(url_input)
layout.addWidget(load_button)
layout.addWidget(web_view)

# Setting layout to window
window.setLayout(layout)

# Defining a function to load URL when button is clicked
def load_url():
    # Getting the URL from line edit widget
    url = url_input.text()
    # Loading the URL in web view widget
    web_view.load(url)

# Connecting the button click signal to load_url function
load_button.clicked.connect(load_url)

# Showing the window on screen
window.show()

# Running the application loop
app.exec_()