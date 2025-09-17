from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QCursor, QFontDatabase, QFont, QPainter, QColor
from services.config import Configuration
import sys
from screen.window import FramelessWindow
from services.utils import *


if __name__ == '__main__':
    app = QApplication(sys.argv)


    screen = app.primaryScreen()
    size = screen.size()

    config = Configuration()
    config.setSize(size.width(), size.height())

    app.setStyleSheet(f"QWidget {{ color: {config.text_color_primary}; }}")
    window = FramelessWindow(config)
    window.show()

    sys.exit(app.exec_())