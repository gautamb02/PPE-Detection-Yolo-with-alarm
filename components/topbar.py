from PyQt5.QtWidgets import QWidget, QHBoxLayout, QPushButton, QSpacerItem, QSizePolicy
from PyQt5.QtCore import Qt
from PyQt5 import QtCore
from services.config import Configuration


class TopBar(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.initUI()

    def initUI(self):
        layout = QHBoxLayout()
        self.setLayout(layout)

        # Add a spacer to push the buttons to the right
        spacer = QSpacerItem(0, 0, QSizePolicy.Expanding, QSizePolicy.Minimum)
        layout.addItem(spacer)

        minimize_button = QPushButton("-")
        minimize_button.setFixedSize(30, 30)
        minimize_button.setStyleSheet(
            f"""
            background-color: {Configuration.cardbg_primary}; /* Transparent background */
            border: none; /* No border */
            padding:5px;
          border-radius :5px;
            font: bold; /* Bold font */
            font-size:16px;
        """
        )
        minimize_button.clicked.connect(self.parent.showMinimized)

        close_button = QPushButton("X")
        close_button.setFixedSize(30, 30)
        close_button.setStyleSheet(
            f"""
            background-color: {Configuration.cardbg_primary}; /* Transparent background */
            border: none; /* No border */
            padding:5px;
          border-radius :5px;
            font: bold; /* Bold font */
            font-size:16px;
        """
        )
        close_button.clicked.connect(self.parent.close)

        layout.addWidget(minimize_button)
        layout.addWidget(close_button)

        # Set background color from stored variable
        if hasattr(self.parent, "config"):  # Check if parent has 'config' attribute
            background_color = self.parent.config.cardbg_primary
            self.setStyleSheet(f"background-color: {background_color};")
        else:
            self.setStyleSheet("background-color: #f0f0f0;")
