from PyQt5.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt5.QtGui import QPixmap, QFont
from PyQt5 import QtCore

class Heading(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        layout = QHBoxLayout(self)
        layout.setGeometry(QtCore.QRect(0, 0, 0, 0))
        layout.setContentsMargins(0, 0, 0, 0)  # Remove margins for a cleaner look
        print(layout.maximumSize())

        # Add text
        text_label = QLabel("PPE Detection with Alarm", self)
        text_label.setStyleSheet("""
            font-size: 40px; /* Adjust font size as needed */
            font-weight: bold;
         
            padding-left: 10px; /* Add padding to separate from the image */
        """)
        layout.addWidget(text_label)

        # Adjust spacing and alignment within the layout
        layout.setSpacing(10)
