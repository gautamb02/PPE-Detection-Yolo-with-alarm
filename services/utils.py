from PyQt5.QtGui import QFontDatabase, QFont
from PyQt5.QtWidgets import QApplication

FONT_PATH = "assets/fonts/inter.ttf"


def load_font():
    font_db = QFontDatabase()
    font_id = font_db.addApplicationFont(FONT_PATH)
    font_families = font_db.applicationFontFamilies(font_id)
    if font_families:
        font_family = font_families[0]
        app_font = QFont(font_family)
        QApplication.setFont(app_font)
        
    else:
        print("Failed to load the font file.")