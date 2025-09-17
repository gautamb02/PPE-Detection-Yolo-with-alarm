from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor
from components.topbar import TopBar
from components.heading import Heading
from services.utils import load_font
from components.content_widget import ContentWidget

class FramelessWindow(QWidget):
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.width = config.app_width
        self.height = config.app_height
        self.initUI()

    def initUI(self):
        print("Screen Size : ", self.width,self.height)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.showMaximized()

        load_font()

        main_layout = QVBoxLayout(self)

        # Create and add TopBar widget
        top_bar_widget = TopBar(self)
        top_bar_widget.setFixedHeight(int(0.05*self.height))  # Set the desired height for the TopBar
        main_layout.addWidget(top_bar_widget, alignment=Qt.AlignTop | Qt.AlignRight)

        # Create and add Heading widget
        heading = Heading(self)
        heading.setFixedHeight(int(0.15*self.height))  # Set the desired height for the Heading
        main_layout.addWidget(heading, alignment=Qt.AlignTop | Qt.AlignHCenter)

        # Create and add ContentWidget
        content_widget = ContentWidget(self,self.config)
        content_widget.setFixedHeight(int(0.8*self.height))
        content_widget.setFixedWidth(int(0.8*self.width))
        content_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        main_layout.addWidget(content_widget,alignment=Qt.AlignTop | Qt.AlignHCenter)

        # Add stretch to make ContentWidget take up remaining space
        main_layout.addStretch()

        # Set spacing and margins for main_layout
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(10)

        self.drag_position = None

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QColor(self.config.background_primary))
        painter.setPen(Qt.NoPen)
        painter.drawRect(self.rect())






#Below Code makes the window draggable
    # def mousePressEvent(self, event):
    #     if event.button() == Qt.LeftButton:
    #         self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
    #         self.setCursor(QCursor(Qt.OpenHandCursor))

    # def mouseMoveEvent(self, event):
    #     if event.buttons() == Qt.LeftButton and self.drag_position:
    #         self.move(event.globalPos() - self.drag_position)

    # def mouseReleaseEvent(self, event):
    #     if event.button() == Qt.LeftButton:
    #         self.drag_position = None
    #         self.setCursor(QCursor(Qt.ArrowCursor))

